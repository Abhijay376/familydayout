-- Family Day Out business dashboard: schema, security, storage (run once in Supabase SQL editor)

-- 1. Profiles: one per account
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text,
  full_name text,
  phone text,
  is_admin boolean not null default false,
  created_at timestamptz not null default now()
);
alter table public.profiles enable row level security;

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as
$$ select coalesce((select is_admin from public.profiles where id = auth.uid()), false) $$;

drop policy if exists "own profile read" on public.profiles;
create policy "own profile read" on public.profiles for select using (id = auth.uid() or public.is_admin());
drop policy if exists "own profile update" on public.profiles;
create policy "own profile update" on public.profiles for update using (id = auth.uid()) with check (id = auth.uid());

-- new account -> profile row
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as
$$ begin
  insert into public.profiles (id, email) values (new.id, new.email) on conflict do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

-- stop users making themselves admin
create or replace function public.protect_profile() returns trigger
language plpgsql as
$$ begin
  if not public.is_admin() and current_user not in ('postgres','supabase_admin') and coalesce(auth.role(),'') <> 'service_role' then new.is_admin := old.is_admin; new.email := old.email; end if;
  return new;
end $$;
drop trigger if exists protect_profile on public.profiles;
create trigger protect_profile before update on public.profiles
  for each row execute function public.protect_profile();

-- 2. Listings
create table if not exists public.listings (
  id uuid primary key default gen_random_uuid(),
  owner uuid not null references auth.users(id) on delete cascade,
  -- business details (owner edits)
  name text not null,
  website text,
  industry text,
  subcategory text,
  suburb text,
  suburb_slug text,
  address text,
  description text,
  hours text,
  prices text,
  booking_url text,
  phone text,
  email text,
  photos text[] not null default '{}',
  sponsor_suburbs text[] not null default '{}',
  claimed_page text,                 -- existing FDO page url, if claiming
  want_done_for_me boolean not null default false,
  -- set by us / Stripe only
  status text not null default 'draft' check (status in ('draft','review','live','changes','hidden','cancelled')),
  verified text not null default 'no' check (verified in ('no','pending','yes')),
  plan text not null default 'free' check (plan in ('free','local','regional')),
  payment text not null default 'none' check (payment in ('none','active','past_due','cancelled')),
  paid_until timestamptz,
  stripe_customer text,
  stripe_subscription text,
  score int,
  review_notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.listings enable row level security;
create index if not exists listings_owner_idx on public.listings(owner);
create index if not exists listings_sponsor_idx on public.listings using gin (sponsor_suburbs);

drop policy if exists "owner read" on public.listings;
create policy "owner read" on public.listings for select using (owner = auth.uid() or public.is_admin());
drop policy if exists "owner insert" on public.listings;
create policy "owner insert" on public.listings for insert with check (owner = auth.uid());
drop policy if exists "owner update" on public.listings;
create policy "owner update" on public.listings for update using (owner = auth.uid() or public.is_admin()) with check (owner = auth.uid() or public.is_admin());
drop policy if exists "admin delete" on public.listings;
create policy "admin delete" on public.listings for delete using (public.is_admin() or owner = auth.uid());

-- owners can't change status/plan/payment etc; plan limits on photos and suburbs; edits go back to review
create or replace function public.guard_listing() returns trigger
language plpgsql set search_path = public as
$$ declare max_sub int; max_photo int;
begin
  if not public.is_admin() and coalesce(auth.role(),'') <> 'service_role' and current_user not in ('postgres','supabase_admin') then
    if tg_op = 'INSERT' then
      new.status := 'review'; new.verified := 'no'; new.plan := 'free'; new.payment := 'none';
      new.paid_until := null; new.stripe_customer := null; new.stripe_subscription := null;
      new.score := null; new.review_notes := null;
    else
      new.owner := old.owner; new.verified := old.verified; new.plan := old.plan; new.payment := old.payment;
      new.paid_until := old.paid_until; new.stripe_customer := old.stripe_customer; new.stripe_subscription := old.stripe_subscription;
      new.score := old.score; new.review_notes := old.review_notes;
      -- owner may hide/cancel their own listing; any other edit goes back to review
      if new.status not in ('hidden','cancelled') then new.status := 'review'; end if;
    end if;
  end if;
  max_sub := case new.plan when 'local' then 10 when 'regional' then 20 else 0 end;
  max_photo := case new.plan when 'local' then 10 when 'regional' then 20 else 1 end;
  if coalesce(array_length(new.sponsor_suburbs,1),0) > max_sub then
    new.sponsor_suburbs := new.sponsor_suburbs[1:max_sub];
  end if;
  if coalesce(array_length(new.photos,1),0) > max_photo then
    new.photos := new.photos[1:max_photo];
  end if;
  new.updated_at := now();
  return new;
end $$;
drop trigger if exists guard_listing on public.listings;
create trigger guard_listing before insert or update on public.listings
  for each row execute function public.guard_listing();

-- 3. Public read: only safe columns, only live listings
create or replace view public.public_listings with (security_invoker = false) as
  select id, name, website, industry, subcategory, suburb, suburb_slug, description, hours, prices,
         booking_url, photos, verified, plan, sponsor_suburbs, claimed_page, updated_at,
         (plan in ('local','regional') and payment = 'active' and (paid_until is null or paid_until > now())) as sponsored
  from public.listings where status = 'live';
grant select on public.public_listings to anon, authenticated;

-- sponsored listings for a suburb page (and optional industry), newest-paid first
create or replace function public.sponsored_for(p_suburb text, p_industry text default null)
returns setof public.public_listings language sql stable security definer set search_path = public as
$$ select * from public.public_listings
   where sponsored and (p_suburb = any(sponsor_suburbs) or suburb_slug = p_suburb)
     and (p_industry is null or industry = p_industry)
   order by plan desc, updated_at desc limit 6 $$;
grant execute on function public.sponsored_for(text, text) to anon, authenticated;

-- 4. Photo storage: public read, owners upload into their own folder, images only, 5 MB
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('listing-photos','listing-photos', true, 5242880, array['image/jpeg','image/png','image/webp'])
on conflict (id) do update set public = true, file_size_limit = 5242880, allowed_mime_types = array['image/jpeg','image/png','image/webp'];

drop policy if exists "photos owner upload" on storage.objects;
create policy "photos owner upload" on storage.objects for insert to authenticated
  with check (bucket_id = 'listing-photos' and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists "photos owner delete" on storage.objects;
create policy "photos owner delete" on storage.objects for delete to authenticated
  using (bucket_id = 'listing-photos' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()));

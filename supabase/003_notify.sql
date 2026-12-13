-- 003: automatic emails + daily check. Run once in the SQL editor.
-- 1. new columns
alter table public.listings add column if not exists needs_review boolean not null default false;
alter table public.listings add column if not exists notified jsonb not null default '{}'::jsonb;
alter table public.listings add column if not exists reviewed_at timestamptz;

-- 2. guard: owners can't touch status/plan/payment/notes/notified. Edits to a LIVE listing stay live (flagged for the daily check),
--    edits to anything else go to review. Plan caps photos and suburbs.
create or replace function public.guard_listing() returns trigger
language plpgsql set search_path = public as
$$ declare max_sub int; max_photo int;
begin
  if not public.is_admin() and coalesce(auth.role(),'') <> 'service_role' and current_user not in ('postgres','supabase_admin') then
    if tg_op = 'INSERT' then
      new.status := 'review'; new.verified := 'no'; new.plan := 'free'; new.payment := 'none';
      new.paid_until := null; new.stripe_customer := null; new.stripe_subscription := null;
      new.score := null; new.review_notes := null; new.notified := '{}'::jsonb; new.needs_review := true; new.reviewed_at := null;
    else
      new.owner := old.owner; new.verified := old.verified; new.plan := old.plan; new.payment := old.payment;
      new.paid_until := old.paid_until; new.stripe_customer := old.stripe_customer; new.stripe_subscription := old.stripe_subscription;
      new.score := old.score; new.review_notes := old.review_notes; new.notified := old.notified; new.reviewed_at := old.reviewed_at;
      if new.status in ('hidden','cancelled') then
        null;                                   -- owner may hide/cancel
      elsif old.status = 'live' then
        new.status := 'live'; new.needs_review := true;   -- stays on the site, checked in the daily run
      else
        new.status := 'review'; new.needs_review := true;
      end if;
    end if;
  end if;
  max_sub := case new.plan when 'local' then 10 else 20 end;   -- free keeps up to 20 saved (shown only while paid)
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

-- 3. call the notify function when something that matters changes
create extension if not exists pg_net;
create or replace function public.listing_changed() returns trigger
language plpgsql security definer set search_path = public as
$$ begin
  perform net.http_post(
    url := 'https://xacvwrgykbwreasmqjxg.supabase.co/functions/v1/notify',
    body := jsonb_build_object('id', new.id),
    headers := '{"Content-Type":"application/json"}'::jsonb);
  return new;
end $$;
drop trigger if exists listing_notify_ins on public.listings;
create trigger listing_notify_ins after insert on public.listings for each row execute function public.listing_changed();
drop trigger if exists listing_notify_upd on public.listings;
create trigger listing_notify_upd after update on public.listings for each row
  when (old.status is distinct from new.status or old.plan is distinct from new.plan or old.payment is distinct from new.payment
        or old.sponsor_suburbs is distinct from new.sponsor_suburbs or old.review_notes is distinct from new.review_notes)
  execute function public.listing_changed();

-- 4. daily run log (stops the daily job being run more than once a day)
create table if not exists public.job_runs (name text primary key, last_run timestamptz);
alter table public.job_runs enable row level security;

-- 5. daily check at 9:05am Melbourne (22:05 UTC in summer; close enough in winter)
create extension if not exists pg_cron;
select cron.unschedule('fdo-daily') where exists (select 1 from cron.job where jobname = 'fdo-daily');
select cron.schedule('fdo-daily', '5 22 * * *', $c$ select net.http_post(
  url := 'https://xacvwrgykbwreasmqjxg.supabase.co/functions/v1/notify',
  body := '{"daily":true}'::jsonb, headers := '{"Content-Type":"application/json"}'::jsonb) $c$);

-- 6. public view: add the listing page fields the site shows (only live listings, safe columns)
create or replace view public.public_listings with (security_invoker = false) as
  select id, name, website, industry, subcategory, suburb, suburb_slug, description, hours, prices,
         booking_url, photos, verified, plan, sponsor_suburbs, claimed_page, updated_at,
         (plan in ('local','regional') and payment = 'active' and (paid_until is null or paid_until > now())) as sponsored,
         address, case when plan in ('local','regional') and payment = 'active' then phone end as phone,
         case when plan in ('local','regional') and payment = 'active' then email end as email
  from public.listings where status = 'live';
grant select on public.public_listings to anon, authenticated;

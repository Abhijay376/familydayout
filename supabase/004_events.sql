-- 004: business events (What's on) from the dashboard. Local 2 a month, Regional unlimited, Free none.
create table if not exists public.events (
  id uuid primary key default gen_random_uuid(),
  listing_id uuid not null references public.listings(id) on delete cascade,
  owner uuid not null references auth.users(id) on delete cascade,
  title text not null,
  starts_on date not null,
  ends_on date,
  times text,
  price text,
  booking_url text,
  description text,
  photo text,
  status text not null default 'review' check (status in ('review','live','changes','hidden')),
  needs_review boolean not null default true,
  review_notes text,
  notified jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.events enable row level security;
create index if not exists events_listing_idx on public.events(listing_id);
create index if not exists events_dates_idx on public.events(starts_on, ends_on);

drop policy if exists "events owner read" on public.events;
create policy "events owner read" on public.events for select using (owner = auth.uid() or public.is_admin());
drop policy if exists "events owner insert" on public.events;
create policy "events owner insert" on public.events for insert with check (owner = auth.uid());
drop policy if exists "events owner update" on public.events;
create policy "events owner update" on public.events for update using (owner = auth.uid() or public.is_admin()) with check (owner = auth.uid() or public.is_admin());
drop policy if exists "events owner delete" on public.events;
create policy "events owner delete" on public.events for delete using (owner = auth.uid() or public.is_admin());

create or replace function public.guard_event() returns trigger
language plpgsql set search_path = public as
$$ declare l record; n int;
begin
  if public.is_admin() or coalesce(auth.role(),'') = 'service_role' or current_user in ('postgres','supabase_admin') then
    new.updated_at := now(); return new;
  end if;
  select * into l from public.listings where id = new.listing_id;
  if l is null or l.owner <> auth.uid() then raise exception 'Not your listing'; end if;
  if not (l.plan in ('local','regional') and l.payment = 'active' and (l.paid_until is null or l.paid_until > now())) then
    raise exception 'Events are part of the Local and Regional plans. Upgrade your listing to add events.';
  end if;
  if new.ends_on is not null and new.ends_on < new.starts_on then raise exception 'The end date is before the start date.'; end if;
  if tg_op = 'INSERT' then
    if l.plan = 'local' then
      select count(*) into n from public.events
       where listing_id = new.listing_id and status <> 'hidden'
         and date_trunc('month', starts_on) = date_trunc('month', new.starts_on);
      if n >= 2 then raise exception 'The Local plan includes 2 events a month. Upgrade to Regional for unlimited events.'; end if;
    end if;
    new.owner := auth.uid(); new.status := 'review'; new.needs_review := true; new.review_notes := null; new.notified := '{}'::jsonb;
  else
    new.owner := old.owner; new.listing_id := old.listing_id; new.review_notes := old.review_notes; new.notified := old.notified;
    if new.status = 'hidden' then null;
    elsif old.status = 'live' then new.status := 'live'; new.needs_review := true;
    else new.status := 'review'; new.needs_review := true; end if;
  end if;
  new.updated_at := now();
  return new;
end $$;
drop trigger if exists guard_event on public.events;
create trigger guard_event before insert or update on public.events for each row execute function public.guard_event();

-- emails for events go through the same notify function
create or replace function public.event_changed() returns trigger
language plpgsql security definer set search_path = public as
$$ begin
  perform net.http_post(url := 'https://xacvwrgykbwreasmqjxg.supabase.co/functions/v1/notify',
    body := jsonb_build_object('event_id', new.id), headers := '{"Content-Type":"application/json"}'::jsonb);
  return new;
end $$;
drop trigger if exists event_notify on public.events;
drop trigger if exists event_notify_ins on public.events;
create trigger event_notify_ins after insert on public.events for each row execute function public.event_changed();
drop trigger if exists event_notify_upd on public.events;
create trigger event_notify_upd after update on public.events for each row
  when (old.status is distinct from new.status or old.review_notes is distinct from new.review_notes)
  execute function public.event_changed();

-- public: live, upcoming events of listings with an active paid plan
create or replace view public.public_events with (security_invoker = false) as
  select e.id, e.listing_id, e.title, e.starts_on, coalesce(e.ends_on, e.starts_on) as ends_on, e.times, e.price, e.booking_url,
         e.description, e.photo, l.name as business, l.suburb, l.suburb_slug, l.industry, l.claimed_page, l.plan
  from public.events e join public.listings l on l.id = e.listing_id
  where e.status = 'live' and l.status = 'live' and coalesce(e.ends_on, e.starts_on) >= (now() at time zone 'Australia/Melbourne')::date
    and l.plan in ('local','regional') and l.payment = 'active' and (l.paid_until is null or l.paid_until > now());
grant select on public.public_events to anon, authenticated;

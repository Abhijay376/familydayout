-- Stripe -> listings sync (used by the stripe-webhook Edge Function with the service role)
create table if not exists public.stripe_events (
  id text primary key, type text, created_at timestamptz not null default now(), payload jsonb
);
alter table public.stripe_events enable row level security;  -- no policies: service role only

create table if not exists public.stripe_subs (
  id text primary key, customer text, product text, interval text, status text,
  period_end timestamptz, updated_at timestamptz not null default now()
);
alter table public.stripe_subs enable row level security;

drop policy if exists "admin read events" on public.stripe_events;
create policy "admin read events" on public.stripe_events for select using (public.is_admin());
drop policy if exists "admin read subs" on public.stripe_subs;
create policy "admin read subs" on public.stripe_subs for select using (public.is_admin());

-- copy a subscription's state onto any listing linked to it
create or replace function public.apply_sub(p_sub text) returns void
language plpgsql security definer set search_path = public as
$$ declare s record; v_plan text; v_pay text;
begin
  select * into s from public.stripe_subs where id = p_sub;
  if not found then return; end if;
  v_plan := case s.product when 'prod_VnbYSMk3YGPhWz' then 'local' when 'prod_VnbaXmDeOsThge' then 'regional' else null end;
  v_pay := case when s.status in ('active','trialing') then 'active'
                when s.status in ('past_due','unpaid','incomplete') then 'past_due'
                else 'cancelled' end;
  update public.listings set
    plan = coalesce(v_plan, plan),
    payment = v_pay,
    paid_until = s.period_end,
    stripe_customer = coalesce(s.customer, stripe_customer)
  where stripe_subscription = p_sub;
end $$;
revoke all on function public.apply_sub(text) from public, anon, authenticated;

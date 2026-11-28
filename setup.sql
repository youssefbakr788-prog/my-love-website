-- Shared public site: anyone with the public key can read and insert events. No private data.
create table if not exists public.lola_events (seq bigint generated always as identity primary key, id uuid unique not null, kind text not null check(kind in ('heart','add','mark','delete')), payload jsonb not null);
alter table public.lola_events enable row level security;
create policy "read shared events" on public.lola_events for select to anon using (true);
create policy "insert shared events" on public.lola_events for insert to anon with check (true);
grant select, insert on public.lola_events to anon;

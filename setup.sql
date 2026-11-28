-- LOLA V9 schema. Authentication must be configured before cloud sync works.
-- IMPORTANT: NO anon public access; this protects mood, presence, and notifications.
create table if not exists public.lola_v9_events (
  seq bigint generated always as identity primary key,
  id uuid unique not null,
  kind text not null check (kind in ('hug','gift','heart','mood','event','army','movie','general')),
  payload jsonb not null default '{}'::jsonb,
  at timestamptz not null default now(),
  actor text not null check (actor in ('y','l','unknown'))
);
create table if not exists public.lola_v9_presence (
  actor text primary key check (actor in ('y','l')),
  seen_at timestamptz not null default now()
);
alter table public.lola_v9_events enable row level security;
alter table public.lola_v9_presence enable row level security;
revoke all on public.lola_v9_events from anon, authenticated;
revoke all on public.lola_v9_presence from anon, authenticated;
-- Deliberately no policies: use Supabase Auth (two identities) and private room-scoped
-- RLS before granting authenticated select/insert/update. Do not create 
-- unrestricted anon policies for private messages.

-- =====================================================================
-- IELTS C1 × Sư phạm Anh Studio — cài đặt tài khoản & đồng bộ tiến độ
-- Cách dùng: Supabase › SQL Editor › New query › dán toàn bộ file › Run.
-- Chạy lại nhiều lần vẫn an toàn.
-- =====================================================================

-- 1) Hồ sơ người học (họ tên, trường · lớp)
create table if not exists public.spa_profiles (
  id           uuid primary key references auth.users (id) on delete cascade,
  full_name    text not null default '' check (char_length(full_name) <= 80),
  school_class text not null default '' check (char_length(school_class) <= 120),
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);

-- 2) Toàn bộ tiến độ học của một người (1 dòng / người, dạng JSON)
create table if not exists public.spa_progress (
  user_id           uuid primary key references auth.users (id) on delete cascade,
  state             jsonb not null check (jsonb_typeof(state) = 'object' and pg_column_size(state) < 1000000),
  client_updated_at timestamptz,
  updated_at        timestamptz not null default now()
);

-- 3) Tự cập nhật cột updated_at mỗi lần sửa
create or replace function public.spa_touch_updated_at()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  new.updated_at := now();
  return new;
end;
$$;

drop trigger if exists spa_profiles_touch on public.spa_profiles;
create trigger spa_profiles_touch before update on public.spa_profiles
  for each row execute function public.spa_touch_updated_at();

drop trigger if exists spa_progress_touch on public.spa_progress;
create trigger spa_progress_touch before update on public.spa_progress
  for each row execute function public.spa_touch_updated_at();

-- 4) Tạo sẵn hồ sơ khi có người đăng ký (lấy họ tên, trường · lớp từ form đăng ký)
create or replace function public.spa_handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.spa_profiles (id, full_name, school_class)
  values (
    new.id,
    left(coalesce(new.raw_user_meta_data ->> 'full_name', ''), 80),
    left(coalesce(new.raw_user_meta_data ->> 'school_class', ''), 120)
  )
  on conflict (id) do nothing;
  return new;
end;
$$;

drop trigger if exists spa_on_auth_user_created on auth.users;
create trigger spa_on_auth_user_created after insert on auth.users
  for each row execute function public.spa_handle_new_user();

-- 5) Bảo mật: mỗi người chỉ đọc / ghi được dữ liệu của chính mình
alter table public.spa_profiles enable row level security;
alter table public.spa_progress enable row level security;

revoke all on public.spa_profiles, public.spa_progress from anon;
grant select, insert, update, delete on public.spa_profiles, public.spa_progress to authenticated;

drop policy if exists "spa_profiles_select_own" on public.spa_profiles;
drop policy if exists "spa_profiles_insert_own" on public.spa_profiles;
drop policy if exists "spa_profiles_update_own" on public.spa_profiles;
drop policy if exists "spa_profiles_delete_own" on public.spa_profiles;
create policy "spa_profiles_select_own" on public.spa_profiles for select to authenticated using ((select auth.uid()) = id);
create policy "spa_profiles_insert_own" on public.spa_profiles for insert to authenticated with check ((select auth.uid()) = id);
create policy "spa_profiles_update_own" on public.spa_profiles for update to authenticated using ((select auth.uid()) = id) with check ((select auth.uid()) = id);
create policy "spa_profiles_delete_own" on public.spa_profiles for delete to authenticated using ((select auth.uid()) = id);

drop policy if exists "spa_progress_select_own" on public.spa_progress;
drop policy if exists "spa_progress_insert_own" on public.spa_progress;
drop policy if exists "spa_progress_update_own" on public.spa_progress;
drop policy if exists "spa_progress_delete_own" on public.spa_progress;
create policy "spa_progress_select_own" on public.spa_progress for select to authenticated using ((select auth.uid()) = user_id);
create policy "spa_progress_insert_own" on public.spa_progress for insert to authenticated with check ((select auth.uid()) = user_id);
create policy "spa_progress_update_own" on public.spa_progress for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
create policy "spa_progress_delete_own" on public.spa_progress for delete to authenticated using ((select auth.uid()) = user_id);

-- 6) Hàm trigger chỉ chạy nội bộ, không cho gọi trực tiếp qua API
revoke execute on function public.spa_handle_new_user() from public, anon, authenticated;
revoke execute on function public.spa_touch_updated_at() from public, anon, authenticated;

-- ===================== Trang Quản trị (thêm 22/12/2026) =====================
create table if not exists public.spa_admins (
  user_id uuid primary key references auth.users(id) on delete cascade,
  added_at timestamptz not null default now()
);
alter table public.spa_admins enable row level security;
create policy "spa_admins_read_own" on public.spa_admins for select to authenticated using (user_id = (select auth.uid()));
revoke all on public.spa_admins from anon;
grant select on public.spa_admins to authenticated;

create or replace function public.spa_is_admin()
returns boolean language sql stable security invoker set search_path = ''
as $$ select exists (select 1 from public.spa_admins a where a.user_id = (select auth.uid())); $$;

-- Chỉ trả dữ liệu khi người gọi có trong spa_admins (kiểm tra bên trong hàm)
create or replace function public.spa_admin_users()
returns table (id uuid, email text, full_name text, school_class text, created_at timestamptz, last_sign_in_at timestamptz,
  progress_updated_at timestamptz, profile jsonb, last_bands jsonb, tests_done integer, xp integer, streak integer)
language plpgsql stable security definer set search_path = '' as $$
begin
  if not exists (select 1 from public.spa_admins a where a.user_id = (select auth.uid())) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  return query
  select u.id, u.email::text, p.full_name, p.school_class, u.created_at, u.last_sign_in_at, g.updated_at, g.state -> 'profile',
         case when jsonb_typeof(g.state -> 'bandHistory') = 'array' and jsonb_array_length(g.state -> 'bandHistory') > 0
              then (g.state -> 'bandHistory') -> (jsonb_array_length(g.state -> 'bandHistory') - 1) end,
         case when jsonb_typeof(g.state -> 'testResults') = 'object' then (select count(*)::int from jsonb_object_keys(g.state -> 'testResults')) else 0 end,
         coalesce((g.state ->> 'xp')::int, 0), coalesce((g.state ->> 'streak')::int, 0)
  from auth.users u left join public.spa_profiles p on p.id = u.id left join public.spa_progress g on g.user_id = u.id
  where not exists (select 1 from public.spa_admins x where x.user_id = u.id)   -- tách tài khoản quản trị khỏi danh sách học viên (24/12/2026)
  order by u.created_at desc;
end; $$;
revoke execute on function public.spa_is_admin() from public, anon;
revoke execute on function public.spa_admin_users() from public, anon;
grant execute on function public.spa_is_admin() to authenticated;
grant execute on function public.spa_admin_users() to authenticated;
-- Thêm quản trị viên: insert into public.spa_admins (user_id) select id from auth.users where email = '<email>';

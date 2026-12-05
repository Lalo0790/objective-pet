-- Objective PET schema (B1 Preliminary). Same Supabase project as objective-ielts / objective-ket / objective-first,
-- own "pet_" tables, own storage bucket (pet-speaking) and Row Level Security. Does not touch ket_ / fce_ / ielts tables.
create table if not exists public.pet_profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  role text not null check (role in ('student','teacher')),
  display_name text not null,
  created_at timestamptz default now(),
  exercises_per_week int not null default 5 check (exercises_per_week in (3, 5)),
  start_date date,
  study_days int[],
  placement_required boolean not null default true,
  five_from date,
  week2_start date
);

create or replace function public.pet_is_teacher() returns boolean
language sql stable security definer set search_path = public as $$
  select exists(select 1 from pet_profiles where id = auth.uid() and role = 'teacher');
$$;
create or replace function public.pet_is_member() returns boolean
language sql stable security definer set search_path = public as $$
  select exists(select 1 from pet_profiles where id = auth.uid());
$$;

-- Shared default calendar (id=1). Per-student dates live on pet_profiles.start_date.
create table if not exists public.pet_settings (
  id int primary key default 1 check (id = 1),
  student_id uuid references auth.users(id),
  start_date date not null default date '2026-12-07',
  exam_date date not null default date '2027-06-01',
  exam_tentative boolean not null default true,
  study_days int[] not null default '{1,2,3,4,5}',
  exam_kind text not null default 'schools' check (exam_kind in ('schools','standard')),
  updated_at timestamptz default now()
);

create table if not exists public.pet_submissions (
  id bigserial primary key,
  student_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  week_start date not null,
  task_id text not null,
  skill text not null,
  title text,
  kind text,
  answers jsonb,
  auto_score numeric,
  auto_max numeric,
  text_answer text,
  audio_path text,
  meta jsonb,
  created_at timestamptz default now(),
  updated_at timestamptz default now(),
  unique (student_id, task_id)
);

create table if not exists public.pet_item_feedback (
  submission_id bigint primary key references public.pet_submissions(id) on delete cascade,
  comment text,
  grade numeric(3,1),
  updated_at timestamptz default now()
);

create table if not exists public.pet_weekly_reviews (
  id bigserial primary key,
  student_id uuid not null references auth.users(id) on delete cascade,
  week_start date not null,
  grade_reading numeric(3,1),
  grade_listening numeric(3,1),
  grade_writing numeric(3,1),
  grade_speaking numeric(3,1),
  comment_reading text,
  comment_listening text,
  comment_writing text,
  comment_speaking text,
  summary text,
  published boolean default true,
  updated_at timestamptz default now(),
  unique (student_id, week_start)
);

alter table pet_profiles enable row level security;
alter table pet_settings enable row level security;
alter table pet_submissions enable row level security;
alter table pet_item_feedback enable row level security;
alter table pet_weekly_reviews enable row level security;

drop policy if exists pet_p_profiles_read on pet_profiles;
create policy pet_p_profiles_read on pet_profiles for select to authenticated using (id = auth.uid() or pet_is_teacher());

drop policy if exists pet_p_settings_read on pet_settings;
create policy pet_p_settings_read on pet_settings for select to authenticated using (pet_is_member());
drop policy if exists pet_p_settings_write on pet_settings;
create policy pet_p_settings_write on pet_settings for update to authenticated using (pet_is_teacher()) with check (pet_is_teacher());

drop policy if exists pet_p_sub_read on pet_submissions;
create policy pet_p_sub_read on pet_submissions for select to authenticated using (student_id = auth.uid() or pet_is_teacher());
drop policy if exists pet_p_sub_ins on pet_submissions;
create policy pet_p_sub_ins on pet_submissions for insert to authenticated with check (student_id = auth.uid() and pet_is_member());
drop policy if exists pet_p_sub_upd on pet_submissions;
create policy pet_p_sub_upd on pet_submissions for update to authenticated using (student_id = auth.uid() and pet_is_member()) with check (student_id = auth.uid());
drop policy if exists pet_p_sub_del on pet_submissions;
create policy pet_p_sub_del on pet_submissions for delete to authenticated using (pet_is_teacher());

drop policy if exists pet_p_fb_read on pet_item_feedback;
create policy pet_p_fb_read on pet_item_feedback for select to authenticated using (
  pet_is_teacher() or exists(select 1 from pet_submissions s where s.id = submission_id and s.student_id = auth.uid()));
drop policy if exists pet_p_fb_write on pet_item_feedback;
create policy pet_p_fb_write on pet_item_feedback for all to authenticated using (pet_is_teacher()) with check (pet_is_teacher());

drop policy if exists pet_p_wr_read on pet_weekly_reviews;
create policy pet_p_wr_read on pet_weekly_reviews for select to authenticated using (pet_is_teacher() or (student_id = auth.uid() and published));
drop policy if exists pet_p_wr_write on pet_weekly_reviews;
create policy pet_p_wr_write on pet_weekly_reviews for all to authenticated using (pet_is_teacher()) with check (pet_is_teacher());

-- storage for speaking recordings (own private bucket)
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('pet-speaking','pet-speaking', false, 15728640, array['audio/webm','audio/mp4','audio/ogg','audio/mpeg','audio/wav','audio/aac','audio/x-m4a'])
on conflict (id) do nothing;

drop policy if exists pet_p_audio_ins on storage.objects;
create policy pet_p_audio_ins on storage.objects for insert to authenticated
  with check (bucket_id = 'pet-speaking' and public.pet_is_member() and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists pet_p_audio_upd on storage.objects;
create policy pet_p_audio_upd on storage.objects for update to authenticated
  using (bucket_id = 'pet-speaking' and public.pet_is_member() and (storage.foldername(name))[1] = auth.uid()::text);
drop policy if exists pet_p_audio_read on storage.objects;
create policy pet_p_audio_read on storage.objects for select to authenticated
  using (bucket_id = 'pet-speaking' and ((storage.foldername(name))[1] = auth.uid()::text or public.pet_is_teacher()));

insert into pet_settings (id) values (1) on conflict do nothing;

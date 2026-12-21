-- 번역 함수(translate) 사용 기록 표. Supabase SQL Editor에서 한 번 실행
-- 함수가 관리자 키로만 쓰고 읽음. 페이지(공개 키)로는 읽기·쓰기 모두 불가(RLS 켜고 정책 없음)
create table if not exists public.translate_log (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  ip_hash    text not null,          -- IP 해시 앞 16자리 (원래 IP는 저장 안 함)
  origin     text,                   -- 요청한 페이지 주소
  chars      int  not null default 0, -- 입력 글자 수 (문장 내용은 저장 안 함)
  status     text not null           -- ok · limited · bad_origin · openai_429 · error
);
create index if not exists translate_log_ip_time on public.translate_log (ip_hash, created_at);
create index if not exists translate_log_time    on public.translate_log (created_at);
alter table public.translate_log enable row level security;

-- 여행 뒤 확인용 (SQL Editor에서 실행)
-- select date(created_at at time zone 'Asia/Shanghai') 날짜, status, count(*), count(distinct ip_hash) 접속수
--   from public.translate_log group by 1, 2 order by 1, 2;

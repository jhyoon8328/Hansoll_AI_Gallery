-- ====================================================================
-- login_history 테이블에 nm_email_full_sf 컬럼 추가 SQL 쿼리
-- Supabase 대시보드 -> SQL Editor에서 아래 쿼리를 실행하세요.
-- ====================================================================

-- 1. login_history 테이블에 nm_email_full_sf 컬럼 추가
ALTER TABLE public.login_history 
ADD COLUMN IF NOT EXISTS nm_email_full_sf VARCHAR(255);

-- 2. (선택사항) 컬럼 주석 추가
COMMENT ON COLUMN public.login_history.nm_email_full_sf IS 'Guest 계정 및 사용자 외부 전체 이메일 주소';

# KAIT 홈페이지 (kait.re.kr) 원본

한국정보교사연합회 홈페이지의 원본이다. 이 저장소가 바뀌면 Cloudflare Pages가
Hugo로 사이트를 다시 만들어 게시한다(1~2분).

## 폴더 구조
- `content/` 글과 페이지. 폴더 하나가 글 하나다.
  - `content/_index.md` 첫 화면(소개)
  - `content/notice/날짜/index.md` 공지사항 글. 이미지는 같은 폴더의 `images/`에 둔다.
  - `content/infoletter/날짜/index.md` 정보교육소식지 글.
  - 폴더 이름(날짜 8자리)이 곧 주소다: `content/notice/20260303/` → `/notice/20260303/`
    같은 날 두 번째 글은 `20260303-2`처럼 뒤에 숫자를 붙인다.
- `layouts/` 화면 틀(머리·바닥, 글 화면, 목록 화면)
  - `_markup/render-link.html` 본문 링크 처리: 사이트 밖으로 나가는 링크는 새 창으로 연다
- `static/` 그대로 올라가는 파일
  - `style.css` 모양
  - `_redirects` 옛 주소 → 새 주소 표
  - `_headers`, `robots.txt` 검색 차단(임시 주소에 있는 동안만)
  - `admin/` Sveltia CMS 편집기(`/admin/`으로 접속). 설정은 `admin/config.yml`
  - `uploads/` 편집기가 글 폴더 밖에 올린 파일
- `tools/` 옮기기 도구. `migrate_posts.py`가 Wix 백업의 게시글을 `content/`로 옮기고 `_redirects`의 게시글 부분과 `posts_map.csv`(옛 주소 → 새 주소 표)를 만든다
- `hugo.toml` 사이트 설정(이름, 메뉴, 게시판 목록)

편집기는 Sveltia CMS를 쓴다(2026-11-30 결정). 같은 날 두 번째 글은 폴더 이름 뒤에 -1이 붙는다.

## 게시글 머리말
```
---
title: "글 제목"
date: 2026-03-03T08:05:00+09:00
images:                       # 소식지처럼 이미지를 여러 장 올리는 글만
  - "images/01.png"
  - "images/02.png"
original_url: "..."           # Wix에서 옮긴 글의 옛 주소(넘김 표를 만들 때 쓴다)
---
```
본문에 유튜브 주소만 한 줄로 적으면 영상으로 보인다.

## 내 컴퓨터에서 미리 보기
Hugo(extended)를 설치한 뒤 이 폴더에서 `hugo server`를 실행하고
http://localhost:1313 을 연다.

## Cloudflare Pages 설정
- 빌드 명령: `hugo`
- 출력 폴더: `public`
- 환경 변수: `HUGO_VERSION` = `0.169.0`

## 도메인을 연결할 때
- `tools/` 옮기기 도구. `migrate_posts.py`가 Wix 백업의 게시글을 `content/`로 옮기고 `_redirects`의 게시글 부분과 `posts_map.csv`(옛 주소 → 새 주소 표)를 만든다
- `hugo.toml`의 `noindex`를 `false`로 바꾼다.
- `static/_headers`와 `static/robots.txt`를 지운다.
- `static/_redirects`에 옛 주소 → 새 주소 표가 모두 들어 있는지 확인한다.

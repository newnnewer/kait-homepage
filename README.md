# KAIT 홈페이지 (kait.re.kr) 원본

한국정보교사연합회 홈페이지의 원본이다. 이 저장소가 바뀌면 Cloudflare Pages가
Hugo로 사이트를 다시 만들어 게시한다(1~2분).

## 폴더 구조
- `content/` 글과 페이지. 폴더 하나가 글 하나다.
  - `content/_index.md` 첫 화면(소개)
  - `content/post/날짜-제목/index.md` 게시글. 이미지는 같은 폴더의 `images/`에 둔다.
  - `content/notice/`, `content/정보교육소식지/` 글 목록 페이지.
    머리말의 `category` 값과 같은 분류의 글을 자동으로 모아 보여 준다.
- `layouts/` 화면 틀(머리·바닥, 글 화면, 목록 화면)
- `static/` 그대로 올라가는 파일
  - `style.css` 모양
  - `_redirects` 옛 주소 → 새 주소 표
  - `_headers`, `robots.txt` 검색 차단(임시 주소에 있는 동안만)
- `hugo.toml` 사이트 설정(이름, 메뉴, 글 주소 규칙)

## 게시글 머리말
```
---
title: "글 제목"
date: 2026-03-03T08:05:00+09:00
categories: ["Notice"]        # Notice 또는 infoletter
slug: "글-주소"               # 주소는 /post/글-주소/ 가 된다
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
- `hugo.toml`의 `noindex`를 `false`로 바꾼다.
- `static/_headers`와 `static/robots.txt`를 지운다.
- `static/_redirects`의 시험용 줄을 지우고 실제 표를 넣는다.

# KAIT 홈페이지 (kait.re.kr) 원본

한국정보교사연합회 홈페이지의 원본이다. 이 저장소의 main 이 바뀌면 GitHub Actions가
Hugo로 사이트를 다시 만들어 GitHub Pages에 게시한다(1분쯤).

## 폴더 구조
- `content/` 글과 페이지. 폴더 하나가 글 하나다.
  - `content/_index.md` 첫 화면. 큰 글씨·카드·협력 기관은 머리말에 있다(아래 "첫 화면")
  - `content/about/`, `organization/`, `history/` 등 일반 페이지. 폴더 이름이 주소다
  - `content/sfpc/`, `content/conference/` 여러 페이지 묶음. 묶음의 첫 페이지는 `_index.md`, 그 아래 `2025/index.md` 같은 페이지가 있다
  - `content/notice/날짜/index.md` 공지사항 글. 이미지는 같은 폴더의 `images/`에 둔다.
  - `content/infoletter/날짜/index.md` 정보교육소식지 글.
  - 폴더 이름(날짜 8자리)이 곧 주소다: `content/notice/20260303/` → `/notice/20260303/`
    같은 날 두 번째 글은 편집기가 `20260303-1`처럼 뒤에 숫자를 붙인다.
- `layouts/` 화면 틀
  - `baseof.html` 모든 화면의 머리(로고, 메뉴)와 바닥
  - `home.html` 첫 화면, `page.html` 글·페이지 화면, `section.html` 목록 화면(게시판이 아니면 `_index.md` 내용), `404.html` 없는 주소 안내
  - `_partials/` 조각 틀: `postlist.html`(글 목록), `organization.html`·`person.html`(조직구성 명단), `posters.html`(포스터 카드), `content.html`(본문, 유튜브 주소를 영상으로 바꿈)
  - `_markup/render-link.html` 본문 링크 처리: 사이트 밖으로 나가는 링크는 새 창으로 연다
- `static/` 그대로 올라가는 파일
  - `style.css` 모양. 색은 맨 위 `:root` 줄의 이름들(--accent 등)만 바꾸면 사이트 전체가 바뀐다
  - `logo.png` 머리 부분의 로고
  - `favicon.png`, `favicon.ico`, `apple-touch-icon.png` 브라우저 탭과 휴대폰 홈 화면에 나오는 작은 그림(KAIT 심볼)
  - `_redirects` 옛 주소 → 새 주소 표(아래 "옛 주소 넘김")
  - `admin/` Sveltia CMS 편집기(`/admin/`으로 접속). 설정은 `admin/config.yml`
  - `uploads/` 편집기가 글 폴더 밖에 올린 파일
- `.github/workflows/pages.yml` "사이트 만들어 올리기". main 이 바뀌면 GitHub가 Hugo로 사이트를 만들어 GitHub Pages에 올린다
- `tools/` 도구. `make_redirects.py`는 사이트를 만들 때마다 `_redirects`를 읽어 옛 주소마다 새 주소로 이동하는 페이지를 만든다. `migrate_posts.py`가 Wix 백업의 게시글을 `content/`로 옮기고 `_redirects`의 게시글 부분과 `posts_map.csv`(옛 주소 → 새 주소 표)를 만든다
- `hugo.toml` 사이트 설정(이름, 메뉴, 게시판 목록)

편집기는 Sveltia CMS를 쓴다(2026-11-30 결정). 편집기에는 세 묶음이 있다.
- 공지사항, 정보교육소식지: 글을 쓰고 고치고 지운다.
- 페이지: 메인, 연합회 소개, 조직 구성, 주요 연혁, 주요활동, SFPC, SFPC 아카이브, 한마당 아카이브, 추천도서, 웹사이트를 고친다.
  페이지마다 고칠 수 있는 칸은 `static/admin/config.yml`의 `pages` 묶음에 적혀 있다.
  머리말에 새 항목을 넣으면 이 설정에도 같은 이름의 칸을 넣어야 편집기로 저장할 때 그 항목이 지워지지 않는다.
- 각 연도의 SFPC·정보교사한마당 페이지와 메뉴는 편집기에 없다. 파일을 직접 고친다.

## 메뉴
`hugo.toml`의 `[[menus.main]]` 묶음 하나가 메뉴 하나다. `weight`가 순서다.
`parent`가 있는 묶음은 그 메뉴 아래에 펼쳐지는 하위 메뉴이고, `parent` 값은 상위 메뉴의 `identifier`다.
좁은 화면(900px 이하)에서는 "메뉴" 단추를 눌러야 메뉴가 펼쳐진다.

## 첫 화면
`content/_index.md`의 머리말에서 고친다.
- `tagline`, `headline`, `headline_accent`: 맨 위의 작은 문구와 큰 글씨(`headline_accent`는 강조색)
- 본문: 큰 글씨 아래의 소개 한 문단
- `cards`: 큰 카드(제목 `title`, 설명 `text`, 일시와 장소 `when`(없어도 된다), 링크 글자 `link_text`, 주소 `url`, 그림 `image`)
- `partners`: 협력 기관(이름 `name`, 주소 `url`)
공지사항 6개와 최근 소식지 표지는 자동으로 나온다.

## 칸으로 나눠 저장하는 페이지
- 조직 구성(`content/organization/index.md`): 머리말의 `leaders`, `committee`, `assembly`에 직책·이름·소속을 적는다.
- 포스터 카드(SFPC 아카이브, 한마당 아카이브, 추천도서): 머리말의 `posters` 또는 `posters_small`에 그림과 링크를 적는다.

## 디자인
밝고 부드러운 형(2026-12-01 결정): 옅은 미색 바탕, 흰 둥근 카드, 주황 강조, 글꼴 Gothic A1.
글꼴은 `layouts/baseof.html`에서 구글 글꼴을 불러온다. 못 불러오면 컴퓨터에 있는 글꼴로 보인다.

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

## GitHub Pages 설정
- 저장소 Settings > Pages: Source 는 `GitHub Actions`, Custom domain 은 `kait.re.kr`, Enforce HTTPS 켬
- Hugo 버전은 `.github/workflows/pages.yml`의 `HUGO_VERSION`(지금 `0.169.0`)에서 정한다.
- 올린 뒤 사이트 만들기가 성공했는지는 저장소의 Actions 탭에서 본다. 실패하면 사이트는 직전 상태로 유지된다.
- 도메인의 DNS는 Cloudflare에서 관리한다. kait.re.kr 의 A 네 줄(185.199.108.153 ~ 185.199.111.153)과
  www 의 CNAME(계정이름.github.io)은 모두 "DNS 전용(회색 구름)"으로 둔다. 프록시를 켜면 학교 망에서 막힌다.
- www.kait.re.kr 로 들어오면 GitHub가 kait.re.kr 로 넘겨 준다.

## 옛 주소 넘김
- `static/_redirects`에 Wix 시절의 옛 주소 → 새 주소 표가 들어 있다. 표는 이 파일 한 곳에서만 관리한다.
- GitHub Pages는 이 파일을 직접 읽지 못한다. 그래서 `tools/make_redirects.py`가 옛 주소마다
  "새 주소로 이동"하는 작은 페이지를 만들어 넣는다.
- 폴더 아래 전부를 넘기는 규칙(`*`가 들어간 줄)은 이 방식으로는 동작하지 않아 건너뛴다.
- 글을 지우면 그 글의 줄도 고친다.

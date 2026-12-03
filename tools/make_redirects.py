#!/usr/bin/env python3
"""옛 주소 넘김 페이지 만들기 (GitHub Pages용)

static/_redirects 의 "옛주소  새주소  301" 줄마다, 만들어진 사이트(public) 안에
옛주소/index.html 을 만든다. 그 페이지는 열리자마자 새 주소로 이동한다.
GitHub Pages는 _redirects 파일을 읽지 못하므로 이 방식을 쓴다.

쓰는 법: python3 tools/make_redirects.py static/_redirects public
- "/aitem/*" 처럼 * 가 든 줄은 만들 수 없어 건너뛴다.
- 옛 주소 자리에 이미 실제 페이지가 있으면 덮어쓰지 않고 건너뛴다.
"""
import html
import sys
from pathlib import Path

PAGE = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>주소가 바뀌었습니다</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={to}">
</head>
<body>
<p>주소가 바뀌었습니다. <a href="{to}">새 주소로 이동</a></p>
</body>
</html>
"""


def main(rules_file, out_dir):
    out = Path(out_dir)
    made = skipped = 0
    for line in Path(rules_file).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        old, new = parts[0], parts[1]
        if "*" in old or not old.startswith("/"):
            print(f"건너뜀(만들 수 없는 규칙): {old}")
            skipped += 1
            continue
        target = out / old.strip("/") / "index.html"
        if target.exists():
            print(f"건너뜀(이미 페이지가 있음): {old}")
            skipped += 1
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(PAGE.format(to=html.escape(new, quote=True)), encoding="utf-8")
        made += 1
    print(f"넘김 페이지 {made}개 만듦, {skipped}개 건너뜀")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

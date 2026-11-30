#!/usr/bin/env python3
"""Wix 백업의 게시글을 새 사이트(content/)로 옮긴다.

사용법
    python tools/migrate_posts.py <백업 폴더> [--only 2021-03-23]

    <백업 폴더>  manifest.csv와 posts/가 들어 있는 backup 폴더
    --only       작성일이 이 글자로 시작하는 글만 옮긴다(시험용). 번호는 항상 전체 기준으로 매긴다.

하는 일
    1. manifest.csv에서 게시글 목록을 읽는다.
    2. 게시판을 정한다: 카테고리에 infoletter가 있으면 소식지, 나머지는 공지사항.
    3. 주소(폴더 이름)를 정한다: 작성일 8자리. 같은 게시판에 같은 날 글이 여럿이면
       작성 시각이 빠른 순으로 20210323, 20210323-1, 20210323-2 ... (편집기와 같은 규칙)
    4. 백업의 index.md와 images/를 content/<게시판>/<주소>/로 복사한다.
       머리말에서 categories 줄만 뺀다. 소식지는 본문의 이미지를 머리말 images 항목으로 옮긴다.
       가로 1600픽셀을 넘는 이미지는 1600픽셀로 줄인다. Wix에 직접 올렸던 영상(mp4) 줄은 뺀다.
    5. static/_redirects의 게시글 부분을 다시 쓴다(옛 주소 → 새 주소).
    6. tools/posts_map.csv에 전체 159개의 "옛 주소 → 새 주소" 표를 남긴다.

다시 돌려도 된다. 같은 글은 같은 주소로 덮어쓴다.
백업 폴더에 index.md가 없는 글은 건너뛰고 마지막에 알려 준다.
"""
import argparse
import csv
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse

try:
    from PIL import Image, ImageOps
    Image.MAX_IMAGE_PIXELS = None
except ImportError:  # Pillow가 없으면 이미지를 줄이지 않고 그대로 옮긴다
    Image = None

MAX_WIDTH = 1600  # 이보다 넓은 이미지는 이 폭으로 줄인다(원본은 백업에 남는다)
REPO = Path(__file__).resolve().parent.parent
BEGIN = "# 게시글 시작 (tools/migrate_posts.py가 다시 쓴다. 직접 고치지 않는다)"
END = "# 게시글 끝"
IMG_LINE = re.compile(r"^(?:[*-]\s+)?!\[[^\]]*\]\((images/[^)\s]+)\)\s*$")


def board_of(row):
    return "infoletter" if "infoletter" in row["카테고리"].lower() else "notice"


def assign_slugs(rows):
    """글마다 (게시판, 주소)를 정해 row에 넣는다."""
    groups = defaultdict(list)
    for r in rows:
        r["board"] = board_of(r)
        groups[(r["board"], r["작성일"][:10])].append(r)
    for (_, day), group in groups.items():
        group.sort(key=lambda r: (r["작성일"], r["제목"]))
        base = day.replace("-", "")
        for i, r in enumerate(group):
            r["slug"] = base if i == 0 else "%s-%d" % (base, i)


def old_path(row):
    return unquote(urlparse(row["원래주소"]).path)


def convert(text, board):
    """백업 index.md → 새 사이트 index.md"""
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        raise ValueError("머리말(---)을 찾지 못했다")
    head = [ln for ln in m.group(1).split("\n") if not ln.startswith("categories:")]
    body = m.group(2).strip("\n")
    # Wix에 직접 올렸던 영상(mp4)은 사이트에 싣지 않는다. 그 줄은 빼고 본문의 원문 링크만 둔다.
    body = "\n".join(ln for ln in body.split("\n") if "](../../files/" not in ln)
    body = re.sub(r"\n{3,}", "\n\n", body)
    if board == "infoletter":
        images, rest = [], []
        for ln in body.split("\n"):
            im = IMG_LINE.match(ln)
            if im:
                images.append(im.group(1))
            else:
                rest.append(ln)
        if images:
            head.append("images:")
            head += ['  - "%s"' % p for p in images]
        body = re.sub(r"\n{3,}", "\n\n", "\n".join(rest)).strip("\n")
    return "---\n" + "\n".join(head) + "\n---\n" + ("\n" + body + "\n" if body else "")


def shrink(path):
    """가로가 MAX_WIDTH를 넘는 이미지를 그 폭으로 줄인다. 줄였으면 1, 아니면 0."""
    if Image is None:
        return 0
    with Image.open(path) as im:
        if im.width <= MAX_WIDTH:
            return 0
        fmt = im.format
        im = ImageOps.exif_transpose(im)
        im = im.resize((MAX_WIDTH, round(im.height * MAX_WIDTH / im.width)), Image.LANCZOS)
        if fmt == "JPEG":
            im.convert("RGB").save(path, "JPEG", quality=85, optimize=True)
        else:
            im.save(path, fmt, optimize=True)
    return 1


def write_redirects(rows):
    path = REPO / "static" / "_redirects"
    lines = path.read_text(encoding="utf-8").split("\n")
    block = [BEGIN]
    for r in sorted(rows, key=lambda r: (r["작성일"], r["제목"])):
        target = REPO / "content" / r["board"] / r["slug"] / "index.md"
        # 그 주소에 실제로 이 글이 있을 때만 넘긴다(다른 글이 들어 있으면 넘기지 않는다)
        if target.exists() and r["원래주소"] in target.read_text(encoding="utf-8"):
            block.append("%s  /%s/%s/  301" % (old_path(r), r["board"], r["slug"]))
    block.append(END)
    if BEGIN in lines:
        a, b = lines.index(BEGIN), lines.index(END)
        lines[a:b + 1] = block
    else:
        # 처음 돌릴 때: 손으로 넣어 둔 /post/ 줄을 지우고 맨 끝에 붙인다
        lines = [ln for ln in lines if not ln.startswith("/post/")]
        while lines and not lines[-1].strip():
            lines.pop()
        lines += [""] + block
    path.write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
    return len(block) - 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("backup")
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    backup = Path(args.backup)

    with open(backup / "manifest.csv", encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["종류"] == "게시글"]
    no_date = [r["제목"] for r in rows if not r["작성일"]]
    if no_date:
        sys.exit("작성일이 없는 글이 있어 멈춘다: %s" % no_date)
    assign_slugs(rows)

    done, skipped, shrunk = 0, [], 0
    for r in rows:
        if not r["작성일"].startswith(args.only):
            continue
        src = backup / r["저장위치"]
        if not (src / "index.md").exists():
            skipped.append(r["저장위치"])
            continue
        dst = REPO / "content" / r["board"] / r["slug"]
        if dst.exists():
            shutil.rmtree(dst)
        dst.mkdir(parents=True)
        text = (src / "index.md").read_text(encoding="utf-8")
        (dst / "index.md").write_text(convert(text, r["board"]), encoding="utf-8")
        if (src / "images").is_dir():
            shutil.copytree(src / "images", dst / "images")
            shrunk += sum(shrink(p) for p in (dst / "images").iterdir())
        done += 1

    n = write_redirects(rows)
    with open(REPO / "tools" / "posts_map.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["작성일", "게시판", "새주소", "옛주소", "제목"])
        for r in sorted(rows, key=lambda r: (r["작성일"], r["제목"])):
            w.writerow([r["작성일"], r["board"], "/%s/%s/" % (r["board"], r["slug"]), old_path(r), r["제목"]])

    print("옮긴 글 %d개, _redirects의 게시글 줄 %d개, 줄인 이미지 %d장" % (done, n, shrunk))
    if Image is None:
        print("주의: Pillow가 없어 큰 이미지를 줄이지 못했다. pip install pillow 뒤에 다시 돌린다.")
    if skipped:
        print("백업에 index.md가 없어 건너뛴 글 %d개:" % len(skipped))
        for s in skipped:
            print("  ", s)


if __name__ == "__main__":
    main()

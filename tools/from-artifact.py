#!/usr/bin/env python3
"""claude.ai 아티팩트에서 받은 HTML 을 이 사이트의 docs/index.html 로 바꾼다.

아티팩트 HTML 은 <title>·설명·폰트 링크가 <body> 첫머리에 있다. 검색엔진과 카카오톡 링크 미리보기가
읽을 수 있게 <head> 로 옮기고, 파비콘과 링크 미리보기(Open Graph) 태그를 더한다. 본문은 손대지 않는다.

사용법: python3 tools/from-artifact.py <아티팩트 HTML 파일> docs/index.html
"""
import html
import re
import sys

SITE = "https://before-after-club.co.kr/"


def convert(page: str) -> str:
    m = re.match(r"<!doctype html><html>(<head>.*?)</head><body>\n(.*?)(?=<style>)", page, re.S | re.I)
    if not m:
        sys.exit("아티팩트 HTML 첫머리가 예상과 달라요 — <head>…</head><body> 다음에 <style> 이 와야 해요")
    head, lead = m.groups()
    title = re.search(r"<title>(.*?)</title>", lead, re.S)
    desc = re.search(r'<meta name="description" content="([^"]*)">', lead)
    if not title or not desc:
        sys.exit('<title> 이나 <meta name="description"> 을 못 찾았어요')
    t = html.escape(html.unescape(title.group(1).strip()))
    d = desc.group(1)
    # claude.ai 화면에서만 쓰는 태그는 뺀다
    moved = [line for line in lead.strip().splitlines() if 'name="claude:' not in line]
    extra = [
        '<link rel="icon" href="logo.png">',
        '<link rel="apple-touch-icon" href="logo.png">',
        f'<link rel="canonical" href="{SITE}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{t}">',
        f'<meta property="og:title" content="{t}">',
        f'<meta property="og:description" content="{d}">',
        f'<meta property="og:url" content="{SITE}">',
        f'<meta property="og:image" content="{SITE}logo.png">',
        '<meta name="twitter:card" content="summary">',
    ]
    return '<!doctype html><html lang="ko">' + head + "\n" + "\n".join(moved + extra) + "\n</head><body>\n" + page[m.end():]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1:]
    with open(src, encoding="utf-8") as f:
        out = convert(f.read())
    with open(dst, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"{dst} 를 만들었어요")

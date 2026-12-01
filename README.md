# 비포애프터 랜딩 페이지

<https://before-after-club.co.kr> 에 뜨는 페이지입니다. GitHub Pages 가 `docs/` 폴더를 그대로 보여 줍니다.

## 고치는 법

원본은 claude.ai 아티팩트입니다. 아티팩트를 고친 뒤 그 HTML 로 `docs/index.html` 을 다시 만들어 push 하면 1~2분 뒤 사이트에 반영됩니다.

```bash
python3 tools/from-artifact.py <아티팩트 HTML 파일> docs/index.html
```

- 본문은 그대로 두고, 제목·설명을 `<head>` 로 옮기고 파비콘과 링크 미리보기 태그를 더합니다.
- 아티팩트의 로고를 바꿨다면 `docs/logo.png` 도 바꿉니다.
- `docs/CNAME` 은 도메인 연결 설정이라 지우면 안 됩니다.

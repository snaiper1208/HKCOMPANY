# PDF → 웹 문서 뷰어(HTML) 제작 프롬프트 지침서

> **용도**: PDF 문서(전자책·백서·매뉴얼 등)를 웹사이트에서 페이지 단위로 넘겨 보는 **고해상도 웹 뷰어**로 만드는 작업을 언제든 같은 품질로 재현하기 위한 지침서
> **기준 결과물**: `https://aione.kr/RES/web_doc_01/` (프리랜서 생존 백서, 50쪽) — 최종 합격본
> **버전**: v2 (2026-12-15) — v1 + 좌측 패널 펼치기/접기 + 모바일·태블릿 맞춤

---

## 변경 이력

| 버전 | 내용 |
|---|---|
| v1 | 이미지 방식(배율 3·품질 90) 확정, `[hidden]` 버그 수정, 목차·검색·확대·다크모드 |
| **v2** | **좌측 패널 펼치기/접기**(☰ 버튼·T키·Esc·배경 탭), **모바일·태블릿 맞춤**(1024px 이하 오버레이 패널, 600px 이하 상·하단 바 압축, 너비/한쪽 맞춤 전환, 확대 시 왼쪽 잘림 수정, 핀치·스와이프 충돌 방지, 회전 대응, 안전 영역) |

---

## 0. 이 지침서 사용법 (3분 요약)

1. 아래 **[1. 복사용 프롬프트]**의 `{{ }}` 값만 바꿔서 AI에게 PDF와 함께 붙여넣는다.
2. AI가 **[5. 표준 템플릿]**과 **[4. 스크립트]**를 그대로 사용해 `index.html` + `pages/` 폴더를 zip으로 만든다.
3. 서버 폴더에 **`index.html`과 `pages` 폴더를 함께** 올리고 `Ctrl+F5`.
4. 문제가 생기면 **[7. 트러블슈팅]** 표에서 증상으로 찾는다.

### 바꿔야 하는 값 목록

| 변수 | 설명 | 예시 |
|---|---|---|
| `{{문서제목}}` | 상단 바·탭 제목 | 프리랜서 생존 백서 |
| `{{PDF파일}}` | 첨부할 원본 PDF | 프리랜서 생존 백서.pdf |
| `{{배포경로}}` | 서버 실제 폴더 | /data/app/deploy/aione/RES/web_doc_01/ |
| `{{접속URL}}` | 브라우저 주소 (**끝에 `/` 필수**) | https://aione.kr/RES/web_doc_01/ |
| `{{목차시작페이지}}` | 하단 [목차] 버튼이 이동할 페이지 | 2 |

---

## 1. 복사용 프롬프트 (이것만 붙여넣으면 됨)

```text
첨부한 PDF({{PDF파일}})를 웹사이트에서 동작하는 문서 뷰어 HTML로 만들어줘.
아래 "PDF 웹 뷰어 표준 사양 v2"를 반드시 그대로 따르고, 사양에 없는 방식(PDF.js, CDN, base64 내장, PDF 텍스트 재작성)은 쓰지 마.
지침서 5장의 표준 템플릿 index.html을 기반으로 설정값·제목·TOC만 바꾸는 것을 원칙으로 해.

[기본 정보]
- 문서 제목: {{문서제목}}
- 배포 폴더: {{배포경로}}
- 접속 주소: {{접속URL}}
- 하단 [목차] 버튼 이동 페이지: {{목차시작페이지}}

[PDF 웹 뷰어 표준 사양 v2]
1. 방식: PDF를 페이지별 JPG 이미지로 변환(배율 3, JPEG 품질 90 → A4 기준 가로 1785px)하고,
   index.html이 보고 있는 페이지 이미지만 불러온다. 앞뒤 1페이지는 미리 불러온다(preload).
2. 산출물 구조: index.html(약 20KB) + pages/p01.jpg ~ pNN.jpg 를 zip 하나로 제공.
   - 페이지가 100쪽 이상이면 p001.jpg 형식(3자리)으로 하고 코드의 padStart 값도 맞춘다.
3. 외부 의존성 0: CDN·외부 스크립트·폰트·PDF.js 사용 금지. 순수 HTML/CSS/JS 단일 파일.
4. 화면 구성:
   - 상단 바: ☰(패널 접기/펼치기), 문서 제목(길면 … 처리), 축소(－)/맞춤(너비↔한쪽)/확대(＋), 다크모드
   - 진행률 바(현재 페이지/전체)
   - 왼쪽 사이드바: [목차] 탭 / [검색] 탭
   - 본문: 페이지 이미지 카드(흰 배경, 그림자, 가운데 정렬)
   - 하단: ⏮ 처음, ‹ 이전, 페이지 번호 입력 / 전체, 다음 ›, 목차 버튼
5. 좌측 패널 펼치기/접기:
   - PC(1025px 이상): ☰ 또는 T키 → body.sidebar-collapsed 토글, 패널 너비 300px↔0 애니메이션(.22s),
     애니메이션 후 맞춤 크기 재계산. 펼친 상태에서 ☰ 버튼 보라색 강조(aria-expanded).
   - 모바일·태블릿(1024px 이하): ☰ → body.sidebar-open 토글, 패널이 왼쪽에서 오버레이로 슬라이드,
     뒤 배경 어둡게. 목차 항목 클릭·배경 탭·Esc로 닫힘. PC 폭으로 바뀌면 오버레이 상태 정리.
6. 모바일·태블릿 맞춤:
   - 뷰포트: width=device-width, initial-scale=1, viewport-fit=cover / body 높이 100dvh
   - 1024px 이하: 패널을 오버레이로(본문 전체 폭 사용), 본문 여백 14px 10px
   - 600px 이하: 별 아이콘·＋/－·⏮·목차 버튼 숨김(확대는 핀치), 상·하단 바 한 줄 유지, 여백 8px 4px
   - 하단 바: 아이폰 홈바 안전영역 padding-bottom: calc(10px + env(safe-area-inset-bottom))
   - 맞춤 계산: stage의 실제 padding을 getComputedStyle로 읽어서 사용 가능 폭/높이 계산
     · 너비 맞춤 = min(사용 가능 폭, 900px)  · 한쪽 맞춤 = min(사용 가능 폭, 사용 가능 높이 × 페이지 비율)
     · 페이지 비율은 이미지 로드 후 naturalWidth/naturalHeight로 갱신
   - 맞춤 버튼: 확대 중이면 맞춤으로 복귀, 맞춤 상태면 너비↔한쪽 전환(버튼 글자 "너비"/"한쪽")
   - 정렬: .stage는 display:block, .page-card는 width:max-content; margin:0 auto
     (flex 가운데 정렬은 확대 시 왼쪽이 잘려 스크롤 불가 → 사용 금지)
   - 스와이프: 한 손가락 + 가로 이동 > 60px + 가로가 세로의 1.5배 초과 + 가로 스크롤 불가 상태일 때만 넘김
   - resize·orientationchange 시 패널 상태 정리 + 맞춤 재계산
   - 버튼 touch-action:manipulation, 버튼 글자 white-space:nowrap
7. 목차(TOC): PDF의 목차 페이지와 본문 제목을 직접 확인해서
   ['part','구분 제목'], [1,'대목차',페이지], [2,'소목차',페이지] 배열로 작성.
   현재 페이지 이하의 마지막 항목을 강조하고 자동 스크롤.
8. 검색: PDF에 텍스트 레이어가 있는지 먼저 확인.
   - 텍스트가 없으면(이미지형 PDF) → "목차 제목 검색"으로 구현하고 그렇다고 보고.
   - 텍스트가 있으면 → 페이지별 텍스트를 JSON으로 추출해 index.html에 넣고 본문 검색 구현.
9. 조작: ←/→, PageUp/PageDown, Home/End, T(패널), Esc(모바일 패널 닫기), #page=N 주소로 바로가기.
   입력창에 포커스가 있거나 Ctrl/Alt/Meta 조합일 때는 단축키 무시.
10. 확대: 0 = 맞춤 모드, 그 외 0.4~3.0 배율.
11. 상태 박스: "불러오는 중…" / "⚠️ 이미지를 불러오지 못했습니다: (실제 요청 URL)" 두 개.
    실패 시 요청한 전체 URL을 화면과 console.error에 표시.
12. 필수 CSS: [hidden]{display:none !important}  ← 절대 빠뜨리지 말 것(3장 실패 사례 #5)
13. 주석: 각 블록 상단에 "무엇을/왜" 한국어 주석. 수정 가능한 설정값은 맨 위 "설정값" 블록에 모은다.
    CSS @media 기준(1024px)과 JS MOBILE_W 값은 반드시 같게.
14. 저작권: 본문 텍스트를 HTML로 다시 쓰지 않는다(원본 페이지 이미지 표시만).
    외부 공개 시 저작권자 허락이 필요하다는 점을 답변에 한 줄 안내.

[검증 - 반드시 실제로 수행하고 결과를 보고]
- 로컬 http 서버 + 실제 브라우저(Playwright Chromium)로 verify.py 실행:
  ① 이미지 naturalWidth 1785 근처 ② 경고·로딩 박스 computed display = none
  ③ 다음 버튼·목차 클릭 시 페이지 이동 ④ PC 패널 300px→0px→300px
  ⑤ 1400/1024/768/390/360px 모두 가로 넘침 없음(scrollWidth = innerWidth)
  ⑥ 1024 가로에서 한쪽 맞춤 시 페이지 높이 ≤ 영역 높이 ⑦ 모바일 패널 열림 → 목차 클릭 시 닫힘
  ⑧ 콘솔 오류 없음(favicon 404 제외) ⑨ 화면 크기별 스크린샷 육안 확인
- 실행한 것과 못 한 것(예: 실제 운영 서버 접속 불가, 실기기 Safari 미확인)을 구분해서 보고.

[답변 형식]
- 한국어, 결론 먼저. zip 링크, 업로드 위치(index.html + pages 폴더 함께), Ctrl+F5 안내.
- 다운로드 파일명이 "index 5.html"처럼 바뀌면 index.html로 이름 변경하라고 안내.
- 바뀐 점은 표로, 검증 결과는 "확인함/확인 못 함"으로 구분.
```

---

## 2. 최종 확정 사양 (왜 이렇게 하는가)

| 항목 | 확정값 | 이유 |
|---|---|---|
| 렌더링 방식 | **페이지별 JPG 이미지를 필요할 때 로드** | PDF.js 방식은 CDN·서버·워커 의존으로 멈춤/404 발생 |
| 해상도 | 배율 **3** (A4 → 1785×2524px) | 1.6배(952px)는 "해상도가 너무 안 좋다" 피드백 |
| JPEG 품질 | **90** | 75는 글자 번짐 |
| 용량 | index.html 약 20KB + 이미지 약 18MB(50쪽) | 첫 화면은 1장만 받으므로 빠름 |
| 미리 로드 | 현재 ±1 페이지 | 넘길 때 대기 없음 |
| 외부 의존성 | 없음 | 사내망·CSP·CDN 차단 환경에서도 동작 |
| 검색 | 이미지형 PDF는 목차 검색 | 원본에 텍스트 레이어가 없으면 본문 검색은 결과 0 |
| 파일명 | `index.html` (영문), `pages/p01.jpg` (소문자) | 한글·공백 파일명은 서버에 따라 404 |
| 패널 기준 폭 | **1024px** (CSS·JS 동일) | 860px 기준이면 가로 태블릿에서 패널이 본문 300px를 차지 |
| 정렬 방식 | stage `block` + 카드 `margin:0 auto` | flex 가운데 정렬은 확대 시 왼쪽 잘림 |
| 맞춤 모드 | 너비 / 한쪽 전환 | 가로 화면에서 페이지 한 장 전체 보기 필요 |
| 휴대폰 UI | 600px 이하 버튼 축소 | 360px에서 하단 바가 두 줄로 넘침, "맞춤" 글자 줄바꿈 |

---

## 3. 시행착오 기록 (같은 실수 반복 금지)

| # | 시도 | 증상 | 진짜 원인 | 교훈 |
|---|---|---|---|---|
| 1 | PDF.js(CDN) + 같은 폴더 PDF 자동 로드 | 콘솔 `MissingPDFException 404` | 서버에 PDF 파일이 없었음(파일명 불일치) | 자동 로드 대상 파일을 서버에 함께 올렸는지 먼저 확인 |
| 2 | [PDF 열기] 버튼으로 파일 선택 | "PDF 파일만 열 수 있어요" 반복 | `file.type === 'application/pdf'` 검사 — Windows/브라우저에 따라 빈 값 | MIME 대신 `%PDF` 서명 바이트 또는 확장자로 판별 |
| 3 | PDF 연결 후 | "PDF 불러오는 중"에서 멈춤 | **#5와 같은 CSS 버그**(로딩 박스가 계속 덮음) | 증상만 보고 서버/라이브러리 탓하지 말 것 |
| 4 | 이미지 폴더 방식 | "⚠️ 이미지를 불러오지 못했습니다" | 업로드 문제가 아니라 **#5 CSS 버그** | 실제 브라우저로 computed style 검증 |
| 5 | base64 내장 단일 파일 | "⚠️ 페이지를 표시하지 못했습니다" | `.loading{display:flex}`가 HTML `hidden` 속성을 덮어씀 → 숨겨야 할 박스가 이미지를 항상 가림 | **`[hidden]{display:none !important}` 필수** |
| 6 | 원인 추정 | CSP 차단이라고 잘못 안내 | 사용자의 Console에 favicon 404 외 오류 없음 = 서버 정상 신호 | 콘솔이 깨끗하면 코드(CSS/DOM) 쪽을 먼저 의심 |
| 7 | 1.6배·품질 75 이미지 | "해상도가 너무 안 좋아" | 용량 줄이려 낮춘 값 | 배율 3·품질 90 고정 |
| 8 | 860px 기준 반응형 | 가로 태블릿(1024px)에서 패널이 본문을 잠식 | 태블릿을 PC로 취급 | 오버레이 기준 1024px |
| 9 | 휴대폰 360px | 제목·버튼 겹침, "맞춤" 두 줄, 하단 바 두 줄 | 버튼 수·줄바꿈 미제어 | 600px 이하 버튼 숨김, `white-space:nowrap`, 제목 `…` |
| 10 | flex 가운데 정렬 | 확대 시 페이지 왼쪽이 잘리고 스크롤로도 못 봄 | flex `justify-content:center` 의 넘침 특성 | `display:block` + `margin:0 auto` |
| 11 | 고정 여백(32px)으로 폭 계산 | 기기마다 페이지가 화면에 딱 맞지 않음 | 미디어쿼리마다 padding이 다름 | `getComputedStyle`로 실제 padding 읽기 |
| 12 | 스와이프 넘김 | 핀치 확대·세로 스크롤 중 페이지가 넘어감 | 손가락 수·방향 미구분 | 한 손가락 + 가로 우세 + 가로 스크롤 불가 조건 |
| 13 | 작업 환경 초기화 | 이전 산출물 파일 소실 | 대화 중 샌드박스 리셋 | **지침서 5장에 최종 코드 전문 보관** — 이것이 원본 |

> **핵심 교훈**: `display`를 지정한 요소에 `hidden` 속성을 쓰면 숨겨지지 않는다. 이 한 줄이 모든 "멈춤·경고" 증상의 원인이었다.
> **반응형 교훈**: 모바일 확인은 "보인다"가 아니라 **scrollWidth = innerWidth**(가로 넘침 없음)와 **화면 크기별 스크린샷**으로 판단한다.

---

## 4. 스크립트

### 4-1. `convert_pages.py` (PDF → 페이지 이미지)

```python
# -*- coding: utf-8 -*-
"""
PDF → 페이지 이미지(p01.jpg ~ pNN.jpg) 변환 스크립트
사용법:  pip install pymupdf
        python convert_pages.py "원본.pdf" 출력폴더
결과:   출력폴더/pages/p01.jpg ... + 콘솔에 페이지 수·이미지 크기·비율 출력
"""
import sys, os
import fitz  # PyMuPDF

SCALE = 3        # 해상도 배율 (A4 595pt × 3 = 1785px). 2 = 가벼움, 3 = 선명(권장)
QUALITY = 90     # JPEG 품질 (75 = 흐림, 90 = 권장)

pdf_path, out_dir = sys.argv[1], sys.argv[2]
pages_dir = os.path.join(out_dir, "pages")
os.makedirs(pages_dir, exist_ok=True)

doc = fitz.open(pdf_path)
digits = max(2, len(str(doc.page_count)))           # 100쪽 이상이면 p001.jpg 형식
for i, page in enumerate(doc, 1):
    pix = page.get_pixmap(matrix=fitz.Matrix(SCALE, SCALE))
    pix.save(os.path.join(pages_dir, f"p{str(i).zfill(digits)}.jpg"), jpg_quality=QUALITY)

# 텍스트 레이어 존재 여부 확인 → 검색 방식 결정에 사용
text_chars = sum(len(p.get_text().strip()) for p in doc)
print(f"페이지 수: {doc.page_count}            → index.html 의 TOTAL")
print(f"이미지 크기: {pix.width} x {pix.height}px → PAGE_RATIO = {pix.width} / {pix.height}")
print(f"BASE_W 권장값: {round(pix.width / 1.5)}       → index.html 의 BASE_W (배율 3 기준)")
print(f"자릿수: {digits}                   → index.html 의 padStart 값")
print(f"텍스트 글자 수: {text_chars}  → {'본문 검색 가능' if text_chars > 0 else '이미지형 PDF: 목차 검색만 제공'}")
```

실행 (Windows 명령 프롬프트):
```bat
pip install pymupdf
python convert_pages.py "C:\work\원본.pdf" C:\work\web_doc_01
```
성공 출력 예 (50쪽 이미지형 PDF):
```text
페이지 수: 50            → index.html 의 TOTAL
이미지 크기: 1785 x 2524px → PAGE_RATIO = 1785 / 2524
BASE_W 권장값: 1190       → index.html 의 BASE_W (배율 3 기준)
자릿수: 2                   → index.html 의 padStart 값
텍스트 글자 수: 0  → 이미지형 PDF: 목차 검색만 제공
```

### 4-2. `verify.py` (실제 브라우저 검증: PC + 패널 + 모바일/태블릿)

```python
# -*- coding: utf-8 -*-
"""
로컬 서버 + 실제 브라우저(Playwright)로 결과물 검증 (PC + 패널 접기 + 모바일/태블릿)
사용법:  pip install playwright && playwright install chromium
        python verify.py 출력폴더
결과:   콘솔 표 + verify_*.png 스크린샷
"""
import sys, http.server, threading, functools
from playwright.sync_api import sync_playwright

root = sys.argv[1]
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0),
      functools.partial(http.server.SimpleHTTPRequestHandler, directory=root))
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{port}/#page=3"

# 이름, 가로, 세로 (모바일 여부는 1100px 미만)
SIZES = [("pc1400", 1400, 900), ("tab1024", 1024, 768), ("tab768", 768, 1024),
         ("phone390", 390, 844), ("phone360", 360, 740)]

with sync_playwright() as p:
    b = p.chromium.launch()
    errors = []

    def on_console(m):
        """콘솔 오류 수집 (favicon.ico 404는 무시)"""
        if m.type == "error" and "favicon" not in (m.location or {}).get("url", "") + m.text:
            errors.append(m.text)

    # 1) PC 기본 + 패널 접기/펼치기 + 다음 버튼
    pg = b.new_page(viewport={"width": 1400, "height": 900})
    pg.on("console", on_console)
    pg.goto(URL); pg.wait_for_timeout(1500)
    r = pg.evaluate("""[pageImg.src.split('/').pop(), pageImg.naturalWidth,
        getComputedStyle(errBox).display, getComputedStyle(loading).display]""")
    print("페이지 이미지:", r[0], "/ 원본 가로:", r[1], "px")
    print("경고박스 display:", r[2], "/ 로딩박스 display:", r[3], "(둘 다 none이어야 정상)")
    w0 = pg.evaluate("getComputedStyle(sidebar).width")
    pg.click("#menuBtn"); pg.wait_for_timeout(400)
    w1 = pg.evaluate("getComputedStyle(sidebar).width")
    pg.keyboard.press("t"); pg.wait_for_timeout(400)
    w2 = pg.evaluate("getComputedStyle(sidebar).width")
    print(f"PC 패널 너비: {w0} → 접기 {w1} → T키 펼치기 {w2}  (300px → 0px → 300px 정상)")
    pg.click("#nextBtn"); pg.wait_for_timeout(400)
    print("다음 버튼 후 페이지:", pg.evaluate("pageInput.value"))
    pg.close()

    # 2) 화면 크기별 맞춤 (가로 넘침 없음, 페이지 폭)
    print("\n화면 | 문서폭=화면폭? | 페이지폭 | 패널 방식")
    for name, w, h in SIZES:
        pg = b.new_page(viewport={"width": w, "height": h}, is_mobile=w < 1100, has_touch=True)
        pg.on("console", on_console)
        pg.goto(URL); pg.wait_for_timeout(1000)
        sw, iw, imgw, pos = pg.evaluate("""[document.documentElement.scrollWidth, innerWidth,
            Math.round(pageImg.getBoundingClientRect().width), getComputedStyle(sidebar).position]""")
        print(f"{name:9} | {'OK' if sw == iw else '넘침!'} ({sw}/{iw}) | {imgw}px | {'오버레이' if pos == 'absolute' else '고정'}")
        pg.screenshot(path=f"verify_{name}.png")
        if name == "tab1024":                     # 한쪽 맞춤 확인
            pg.click("#zoomFit"); pg.wait_for_timeout(300)
            hh, sh = pg.evaluate("[Math.round(pageImg.getBoundingClientRect().height), stage.clientHeight]")
            print(f"          한쪽 맞춤: 페이지 높이 {hh} ≤ 영역 {sh} → {'OK' if hh <= sh else '넘침'}")
        if name == "phone390":                    # 모바일 패널 열기 → 목차 클릭 시 닫힘
            pg.click("#menuBtn"); pg.wait_for_timeout(400)
            opened = pg.evaluate("getComputedStyle(sidebar).transform") == "none"
            pg.click(".toc-item >> nth=3"); pg.wait_for_timeout(400)
            closed = pg.evaluate("getComputedStyle(sidebar).transform") != "none"
            print(f"          모바일 패널 열림 {opened} / 목차 클릭 후 닫힘 {closed}")
        pg.close()

    print("\n콘솔 오류:", errors or "없음 (favicon 404 제외)")
    b.close()
```

실행:
```bat
pip install playwright
playwright install chromium
python verify.py C:\work\web_doc_01
```

정상 결과 예 (2026-12-15 실제 실행 결과):
```text
페이지 이미지: p03.jpg / 원본 가로: 1785 px
경고박스 display: none / 로딩박스 display: none (둘 다 none이어야 정상)
PC 패널 너비: 300px → 접기 0px → T키 펼치기 300px  (300px → 0px → 300px 정상)
다음 버튼 후 페이지: 4

화면 | 문서폭=화면폭? | 페이지폭 | 패널 방식
pc1400    | OK (1400/1400) | 900px | 고정
tab1024   | OK (1024/1024) | 900px | 오버레이
          한쪽 맞춤: 페이지 높이 624 ≤ 영역 652 → OK
tab768    | OK (768/768) | 748px | 오버레이
phone390  | OK (390/390) | 382px | 오버레이
          모바일 패널 열림 True / 목차 클릭 후 닫힘 True
phone360  | OK (360/360) | 352px | 오버레이

콘솔 오류: 없음 (favicon 404 제외)
```

---

## 5. 표준 템플릿 `index.html` (v2 최종 합격본 전체)

> 새 문서에 쓸 때 **바꿀 곳**:
> ① `<title>`과 상단 `.brand .title`의 문서 제목, `img.alt` 문구(`goTo` 함수 안)
> ② 설정값 `TOTAL`(페이지 수) ③ `padStart(2, …)` 자릿수(100쪽 이상이면 3)
> ④ `TOC` 배열 ⑤ `TOC_PAGE`(하단 [목차] 버튼 이동 페이지)
> ⑥ A4가 아니면 `PAGE_RATIO`, `BASE_W` (convert_pages.py 출력값 그대로)
> **건드리지 말 것**: `[hidden]` 규칙, `MOBILE_W = 1024`와 `@media (max-width: 1024px)` 짝, `.stage`/`.page-card` 정렬 방식

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>프리랜서 생존 백서 · 웹 뷰어</title>
<!--
  프리랜서 생존 백서 - 웹 뷰어 (이미지 방식, 외부 라이브러리 없음)
  [폴더 구조]  index.html  +  pages/p01.jpg ~ p50.jpg
  [방식] 미리 변환한 고해상도 페이지 이미지를 보고 있는 페이지만 불러와 표시
  원본 PDF는 텍스트 레이어가 없는 이미지형이라 본문 검색 대신 '목차 검색'을 제공
  [추가] 좌측 패널 펼치기/접기 (☰ 버튼, 단축키 T)
  [추가] 모바일·태블릿 맞춤: 너비/한쪽 맞춤, 1024px 이하 오버레이 패널, 소형 화면 상단·하단 바 압축
-->
<style>
  /* ---------- 테마 변수 (라이트/다크) ---------- */
  :root{
    --bg:#f4f3f8; --panel:#ffffff; --text:#1f1d2b; --muted:#6b6880;
    --line:#e4e1ee; --accent:#6a3fc1; --accent-weak:#efe9fb; --hl:#e6ff6b;
    --shadow:0 4px 24px rgba(40,20,90,.10);
  }
  [data-theme="dark"]{
    --bg:#15141b; --panel:#1f1e27; --text:#ecebf3; --muted:#a19eb5;
    --line:#2f2d3b; --accent:#a586ff; --accent-weak:#2c2640; --hl:#6c7a1c;
    --shadow:0 4px 24px rgba(0,0,0,.4);
  }
  *{box-sizing:border-box}
  /* 필수: display를 지정한 요소도 hidden 속성이면 반드시 숨김 (빠지면 경고/로딩 박스가 이미지를 덮음) */
  [hidden]{display:none !important}
  html,body{margin:0;height:100%}
  body{height:100dvh}   /* [모바일] 주소창 높이 변화 대응 (미지원 브라우저는 100%) */
  body{font-family:"Pretendard","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
       background:var(--bg);color:var(--text);display:flex;flex-direction:column}
  button,input{font:inherit;color:inherit}
  button{cursor:pointer;touch-action:manipulation}   /* 더블탭 확대 지연 방지 */
  button:disabled{opacity:.4;cursor:default}
  :focus-visible{outline:2px solid var(--accent);outline-offset:2px}

  /* ---------- 상단 바 ---------- */
  header{height:56px;flex:0 0 56px;display:flex;align-items:center;gap:10px;padding:0 14px;
         background:var(--panel);border-bottom:1px solid var(--line);position:relative;z-index:20}
  .brand{font-weight:800;font-size:17px;white-space:nowrap;display:flex;align-items:center;gap:8px;min-width:0;flex:1;overflow:hidden}
  .brand .title{overflow:hidden;text-overflow:ellipsis}   /* [모바일] 제목이 길면 … 처리 (버튼과 겹침 방지) */
  .brand .star{color:var(--accent)}
  .icon-btn{border:1px solid var(--line);background:var(--panel);border-radius:8px;height:36px;min-width:36px;padding:0 10px;white-space:nowrap;flex:0 0 auto}
  .icon-btn:hover:not(:disabled){background:var(--accent-weak)}
  .icon-btn[aria-expanded="true"]{color:var(--accent);border-color:var(--accent)}
  .primary{background:var(--accent);color:#fff;border:none;border-radius:8px;height:36px;padding:0 14px;font-weight:700}

  /* ---------- 레이아웃 ---------- */
  .wrap{flex:1;display:flex;min-height:0;position:relative}
  /* [추가] 패널 접기/펼치기: 너비를 0으로 줄이는 애니메이션 */
  aside{width:300px;flex:0 0 300px;background:var(--panel);border-right:1px solid var(--line);
        display:flex;flex-direction:column;min-height:0;overflow:hidden;
        transition:flex-basis .22s ease,width .22s ease,transform .22s ease}
  body.sidebar-collapsed aside{width:0;flex-basis:0;border-right:none}
  .aside-inner{width:300px;display:flex;flex-direction:column;flex:1;min-height:0}
  .tabs{display:flex;border-bottom:1px solid var(--line)}
  .tabs button{flex:1;border:none;background:none;padding:12px 0;font-weight:700;color:var(--muted);border-bottom:2px solid transparent}
  .tabs button.on{color:var(--accent);border-bottom-color:var(--accent)}
  .pane{flex:1;overflow:auto;padding:10px 8px 30px}

  /* 목차 */
  .toc-part{margin:14px 6px 6px;font-size:12px;font-weight:800;color:var(--accent);letter-spacing:.2px}
  .toc-item{display:flex;justify-content:space-between;gap:8px;width:100%;text-align:left;border:none;background:none;
            padding:8px 10px;border-radius:8px;font-size:14px;line-height:1.35}
  .toc-item.lv2{padding-left:24px;font-size:13px;color:var(--muted)}
  .toc-item:hover{background:var(--accent-weak)}
  .toc-item.active{background:var(--accent-weak);color:var(--accent);font-weight:700}
  .toc-item .pg{color:var(--muted);font-size:12px;flex:0 0 auto}

  /* 검색 */
  .search-box{display:flex;gap:6px;padding:4px 4px 10px}
  .search-box input{flex:1;min-width:0;height:36px;border:1px solid var(--line);border-radius:8px;padding:0 10px;background:var(--bg)}
  .hint{color:var(--muted);font-size:13px;padding:8px 10px;line-height:1.5}

  /* ---------- 본문(뷰어) ---------- */
  main{flex:1;display:flex;flex-direction:column;min-width:0}
  /* [수정] flex 가운데 정렬은 확대 시 왼쪽이 잘려 스크롤이 안 됨 → block + margin:auto 방식 */
  .stage{flex:1;overflow:auto;display:block;padding:24px 16px;-webkit-overflow-scrolling:touch;overscroll-behavior:contain}
  .page-card{background:#fff;box-shadow:var(--shadow);border-radius:6px;overflow:hidden;position:relative;width:max-content;margin:0 auto}
  #pageImg{display:block;max-width:none;height:auto;background:#fff;min-height:200px}
  .loading{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#888;background:#fff;
           padding:16px;text-align:center;word-break:break-all}

  /* 하단 페이지 내비게이션 */
  .pager{flex:0 0 auto;display:flex;align-items:center;justify-content:center;gap:10px;padding:10px 10px calc(10px + env(safe-area-inset-bottom));
         background:var(--panel);border-top:1px solid var(--line);flex-wrap:wrap}
  .pager input{width:56px;height:36px;text-align:center;border:1px solid var(--line);border-radius:8px;background:var(--bg)}
  .progress{height:3px;background:var(--line)}
  .progress > div{height:100%;width:0;background:var(--accent);transition:width .2s}

  /* [추가] 모바일에서 패널 열렸을 때 뒤 배경 어둡게 (누르면 닫힘) */
  .backdrop{display:none}

  /* ---------- 반응형 (모바일) ---------- */
  /* [수정] 태블릿(가로 1024 포함)까지 오버레이 패널 → 본문을 화면 전체 너비로 사용 */
  @media (max-width: 1024px){
    aside{position:absolute;top:0;bottom:0;left:0;z-index:30;width:300px;flex-basis:300px;max-width:85vw;
          transform:translateX(-100%);box-shadow:var(--shadow)}
    body.sidebar-open aside{transform:none}
    body.sidebar-collapsed aside{width:300px;flex-basis:300px}   /* 모바일은 접기 대신 슬라이드 */
    body.sidebar-open .backdrop{display:block;position:absolute;inset:0;z-index:25;background:rgba(0,0,0,.35)}
    .brand .full{display:none}
    .stage{padding:14px 10px}
  }
  /* [추가] 휴대폰(600px 이하): 상단·하단 바를 한 줄로 압축 */
  @media (max-width: 600px){
    header{padding:0 8px;gap:6px}
    .brand{font-size:15px;gap:6px}
    .brand .star{display:none}
    #zoomOut,#zoomIn{display:none}          /* 폰은 두 손가락 확대(핀치) 사용 */
    .icon-btn{padding:0 8px}
    .stage{padding:8px 4px}
    .pager{gap:6px;padding-left:6px;padding-right:6px}
    #firstBtn,#tocJump{display:none}        /* 목차는 ☰ 버튼으로 */
    .pager .icon-btn,.pager .primary{padding:0 10px}
    .pager input{width:48px}
  }
</style>
</head>
<body>
<header>
  <!-- [추가] 좌측 패널 펼치기/접기 버튼 (PC·모바일 공통, 단축키 T) -->
  <button id="menuBtn" class="icon-btn" type="button" aria-controls="sidebar" aria-expanded="true" title="목차 패널 접기/펼치기 (T)">☰</button>
  <div class="brand"><span class="star">✶</span><span class="title">프리랜서 생존 백서</span><span class="full" style="font-weight:500;color:var(--muted);font-size:13px">· 미리보기</span></div>
    <button id="zoomOut" class="icon-btn" type="button" aria-label="축소">－</button>
  <button id="zoomFit" class="icon-btn" type="button" aria-label="화면 맞춤 전환">너비</button>
  <button id="zoomIn"  class="icon-btn" type="button" aria-label="확대">＋</button>
  <button id="themeBtn" class="icon-btn" type="button" aria-label="다크 모드 전환">🌙</button>
</header>
<div class="progress"><div id="progressBar"></div></div>

<div class="wrap">
  <!-- ===== 사이드바: 목차 / 검색 ===== -->
  <aside id="sidebar">
    <div class="aside-inner">
      <div class="tabs" role="tablist">
        <button type="button" class="on" data-tab="tocPane">목차</button>
        <button type="button" data-tab="searchPane">검색</button>
      </div>
      <nav class="pane" id="tocPane" aria-label="목차"></nav>
      <div class="pane" id="searchPane" hidden>
        <form class="search-box" id="searchForm">
          <input id="searchInput" type="search" placeholder="목차 검색 (예: 단가, 문의)" aria-label="목차 검색">
          <button class="primary" type="submit">찾기</button>
        </form>
        <div id="searchResults" aria-live="polite"><p class="hint">목차 제목에서 찾아 해당 페이지로 이동해요.</p></div>
      </div>
    </div>
  </aside>
  <div class="backdrop" id="backdrop"></div>

  <!-- ===== 본문 뷰어 ===== -->
  <main>
    <div class="stage" id="stage">
      <div class="page-card" id="pageCard">
        <img id="pageImg" alt="페이지 이미지">
        <div class="loading" id="loading" hidden>불러오는 중…</div>
        <div class="loading" id="errBox" hidden>⚠️ 이미지를 불러오지 못했습니다.</div>
      </div>
    </div>
    <div class="pager">
      <button id="firstBtn" class="icon-btn" type="button" aria-label="처음">⏮</button>
      <button id="prevBtn" class="icon-btn" type="button">‹ 이전</button>
      <input id="pageInput" type="number" min="1" value="1" aria-label="페이지 번호"> <span id="pageTotal">/ -</span>
      <button id="nextBtn" class="primary" type="button">다음 ›</button>
      <button id="tocJump" class="icon-btn" type="button">목차</button>
    </div>
  </main>
</div>

<script>
(() => {
  'use strict';

  /* =========================================================
     1. 설정값 - 필요 시 이 부분만 수정하세요
     ========================================================= */
  const PAGE_DIR = 'pages/';                                        // 페이지 이미지 폴더 (index.html 기준)
  const TOTAL    = 50;                                              // 전체 페이지 수
  const pageSrc  = n => PAGE_DIR + 'p' + String(n).padStart(2, '0') + '.jpg'; // p01.jpg ~ p50.jpg
  const BASE_W   = 1190;                                            // 확대 배율 기준값 (A4 595pt × 2)
  const TOC_PAGE = 2;                                               // 하단 [목차] 버튼 이동 페이지
  const MOBILE_W = 1024;                                            // 이 너비 이하는 모바일·태블릿(오버레이 패널) - CSS @media 값과 동일하게
  const MAX_FIT_W = 900;                                            // 너비 맞춤 시 최대 표시 폭(px) - PC에서 너무 커지지 않게
  const PAGE_RATIO = 1785 / 2524;                                   // 페이지 가로/세로 비율(A4). 이미지 로드 후 실제 값으로 갱신

  // 목차: [단계(1=대목차,2=소목차, 'part'=구분 제목), 제목, 페이지]
  const TOC = [
    ['part','시작하기'],
    [1,'목차 (요약)',1],
    [1,'상세 목차',2],
    ['part','PART 0. [입문편] 10년차 프리랜서 로드맵 미리보기'],
    [1,'10년치 실패 명세서, 먼저 공개합니다',11],
    [2,'[영수증] 10년간 지불한 수업료',13],
    ['part','PART 1. [기초편] 돈 잘 버는 전문가로 브랜딩 시작하기'],
    [1,'PART 1 들어가며',14],
    [1,'Step 03. 첫 단가표',15],
    [2,'밥 사준다고 계약이 되는 게 아닙니다',16],
    [2,'[자가진단] 내 마음속 단가 체크리스트',17],
    [2,'따라하기 1단계 : 시장 가격 알아내기',19],
    [2,'2단계 : 최소 시급 역계산 · 고정비',20],
    [2,'고정비 2. 필수 앱 구독료',21],
    [2,'3단계 : 첫 단가 정하고 고쳐 나가기',22],
    ['part','PART 2. [영업 편] 포폴 0개로 첫 계약 따내기'],
    [1,'PART 2 들어가며',24],
    [1,'Step 07. 첫 문의',25],
    [2,'실패썰 : 예산부터 / 주도권',25],
    [2,'문의가 오면 확인 답장부터',26],
    [2,'첫 답장 1단계 : 주파수 맞추기',27],
    [2,'2단계 : 퀄리티 기준 알아내기',28],
    [2,'3단계 : 일감 키우는 질문하기',29],
    [2,'4단계 : 예산 알아내기',30],
    [2,'고객 회신 후 : 반응별 다음 행동',32],
    [2,'문의 유형별 첫 답장 4가지',35],
    [2,'유형 1 · 정보가 거의 없는 문의',36],
    [2,'유형 2 · 레퍼런스를 보낸 문의',37],
    [2,'유형 3 · 요구사항이 구체적인 문의',38],
    [2,'유형 4 · 예산이 적은 문의',39],
    [2,'크몽 1,870만 원 계약 따낸 썰',40],
    [2,'꼬치꼬치 물어보는 고객',42],
    ['part','PART 3. [도전 편] 판을 짜는 영업형 대표로 경영하기'],
    [1,'PART 3 들어가며 · 10가지 질문',43],
    [1,'Q1. 혼자 다 하면 안 되는 순간',44],
    [2,'Q1-1 · Q1-2',45],
    [2,'Q1-3 · 업무 스타일 테스트',46],
    [2,'테스트 결과별 확장 미션',47],
    [1,'Q2. 어떤 사람부터 구해야 할까',48],
    [2,'Q2-2 · 따라하기 : 넘길 업무 정하기',49],
    [2,'Q2-3 · 사람 고르는 기준',50]
  ];

  /* =========================================================
     2. 상태 및 DOM 참조
     ========================================================= */
  const $ = id => document.getElementById(id);
  const img = $('pageImg');
  const state = { page: 1, zoom: 0, fit: 'width', ratio: PAGE_RATIO };   // zoom 0 = 맞춤 모드, fit = 'width'(너비) | 'page'(한쪽 전체)
  const isMobile = () => window.innerWidth <= MOBILE_W;

  /* =========================================================
     3. 목차
     ========================================================= */
  function tocButton(lv, title, pg){
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'toc-item' + (lv === 2 ? ' lv2' : '');
    b.dataset.page = pg;
    b.innerHTML = '<span></span><span class="pg">p.' + pg + '</span>';
    b.firstChild.textContent = title;                 // XSS 방지
    b.addEventListener('click', () => { goTo(pg); closeSidebarMobile(); });
    return b;
  }
  function buildToc(){
    const pane = $('tocPane');
    TOC.forEach(([lv, title, pg]) => {
      if (lv === 'part'){
        const h = document.createElement('div');
        h.className = 'toc-part'; h.textContent = title; pane.appendChild(h); return;
      }
      pane.appendChild(tocButton(lv, title, pg));
    });
  }
  function highlightToc(){
    let active = null;
    document.querySelectorAll('#tocPane .toc-item').forEach(it => {
      it.classList.remove('active');
      if (+it.dataset.page <= state.page) active = it;
    });
    if (active){ active.classList.add('active'); active.scrollIntoView({ block: 'nearest' }); }
  }

  /* =========================================================
     4. 페이지 표시 (이미지 교체 + 앞뒤 페이지 미리 불러오기)
     ========================================================= */
  // [수정] 실제 stage 여백(padding)을 읽어서 계산 → 폰/태블릿마다 여백이 달라도 정확히 맞춤
  function applyZoom(){
    const st = $('stage'), cs = getComputedStyle(st);
    const availW = st.clientWidth  - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const availH = st.clientHeight - parseFloat(cs.paddingTop)  - parseFloat(cs.paddingBottom);
    let w;
    if (state.zoom)               w = BASE_W / 2 * state.zoom;                           // 수동 확대
    else if (state.fit === 'page') w = Math.min(availW, availH * state.ratio);           // 한쪽 전체가 보이게
    else                          w = Math.min(availW, MAX_FIT_W);                       // 너비 맞춤
    img.style.width = Math.max(120, Math.floor(w)) + 'px';
    const fb = $('zoomFit');
    fb.textContent = state.fit === 'page' ? '한쪽' : '너비';
    fb.title = state.fit === 'page' ? '한쪽 맞춤 (누르면 너비 맞춤)' : '너비 맞춤 (누르면 한쪽 맞춤)';
  }
  function preload(n){ if (n >= 1 && n <= TOTAL){ const i = new Image(); i.src = pageSrc(n); } }

  function goTo(n){
    n = Math.max(1, Math.min(TOTAL, parseInt(n, 10) || 1));     // 범위 보정
    state.page = n;
    $('errBox').hidden = true;
    $('loading').hidden = false;
    img.src = pageSrc(n);
    img.alt = '프리랜서 생존 백서 ' + n + '페이지';
    $('pageInput').value = n;
    $('prevBtn').disabled = $('firstBtn').disabled = n === 1;
    $('nextBtn').disabled = n === TOTAL;
    $('progressBar').style.width = (n / TOTAL * 100) + '%';
    history.replaceState(null, '', '#page=' + n);
    $('stage').scrollTop = 0;
    highlightToc();
    preload(n + 1); preload(n - 1);
  }
  img.addEventListener('load', () => {
    $('loading').hidden = true;
    if (img.naturalWidth) state.ratio = img.naturalWidth / img.naturalHeight;   // 실제 비율로 갱신
    if (!state.zoom) applyZoom();
  });
  // 실패 시 실제로 요청한 전체 주소를 표시 (원인 확인용)
  img.addEventListener('error', () => {
    $('loading').hidden = true;
    $('errBox').hidden = false;
    $('errBox').textContent = '⚠️ 이미지를 불러오지 못했습니다: ' + img.src;
    console.error('[web_doc] 이미지 로드 실패:', img.src);
  });

  /* =========================================================
     5. 목차 검색 (원본 PDF가 이미지형이라 본문 텍스트 없음)
     ========================================================= */
  function search(q){
    const box = $('searchResults');
    const key = q.trim().toLowerCase();
    box.innerHTML = '';
    const p = document.createElement('p'); p.className = 'hint';
    if (!key){ p.textContent = '검색어를 입력해 주세요.'; box.appendChild(p); return; }
    const hits = TOC.filter(t => t[0] !== 'part' && t[1].toLowerCase().includes(key));
    p.textContent = hits.length ? hits.length + '개 항목을 찾았어요.' : '"' + q.trim() + '" 검색 결과가 없습니다.';
    box.appendChild(p);
    hits.forEach(([lv, title, pg]) => box.appendChild(tocButton(lv, title, pg)));
  }

  /* =========================================================
     6. [추가] 좌측 패널 펼치기/접기
        - PC   : body.sidebar-collapsed 토글 → 패널 너비 0, 본문이 넓어짐
        - 모바일: body.sidebar-open 토글 → 슬라이드 메뉴 + 어두운 배경
        - 맞춤 모드면 애니메이션이 끝난 뒤 페이지 폭을 다시 계산
     ========================================================= */
  const body = document.body;
  function syncMenuBtn(){
    const expanded = isMobile() ? body.classList.contains('sidebar-open')
                                : !body.classList.contains('sidebar-collapsed');
    $('menuBtn').setAttribute('aria-expanded', String(expanded));
    $('menuBtn').setAttribute('aria-label', expanded ? '목차 패널 접기' : '목차 패널 펼치기');
  }
  function toggleSidebar(){
    if (isMobile()) body.classList.toggle('sidebar-open');
    else            body.classList.toggle('sidebar-collapsed');
    syncMenuBtn();
    setTimeout(() => { if (!state.zoom) applyZoom(); }, 240);   // transition(.22s) 이후 재계산
  }
  function closeSidebarMobile(){
    if (isMobile() && body.classList.contains('sidebar-open')){ body.classList.remove('sidebar-open'); syncMenuBtn(); }
  }
  $('menuBtn').addEventListener('click', toggleSidebar);
  $('backdrop').addEventListener('click', closeSidebarMobile);

  /* =========================================================
     7. 기타 이벤트
     ========================================================= */
  $('pageInput').max = TOTAL;
  $('pageTotal').textContent = '/ ' + TOTAL;
  $('prevBtn').addEventListener('click', () => goTo(state.page - 1));
  $('nextBtn').addEventListener('click', () => goTo(state.page + 1));
  $('firstBtn').addEventListener('click', () => goTo(1));
  $('tocJump').addEventListener('click', () => goTo(TOC_PAGE));
  $('pageInput').addEventListener('change', e => goTo(e.target.value));

  const curZoom = () => state.zoom || (img.clientWidth / (BASE_W / 2));
  $('zoomIn').addEventListener('click',  () => { state.zoom = Math.min(3, curZoom() + 0.2); applyZoom(); });
  $('zoomOut').addEventListener('click', () => { state.zoom = Math.max(0.4, curZoom() - 0.2); applyZoom(); });
  // [수정] 맞춤 버튼: 확대 중이면 맞춤으로 복귀, 맞춤 상태면 너비 ↔ 한쪽 전환
  $('zoomFit').addEventListener('click', () => {
    if (state.zoom) state.zoom = 0; else state.fit = state.fit === 'width' ? 'page' : 'width';
    applyZoom();
  });

  // 키보드: ← → PageUp PageDown Home End, T = 패널 접기/펼치기, Esc = 모바일 패널 닫기
  document.addEventListener('keydown', e => {
    if (e.target.tagName === 'INPUT' || e.ctrlKey || e.metaKey || e.altKey) return;
    if (['ArrowRight', 'PageDown'].includes(e.key)) goTo(state.page + 1);
    if (['ArrowLeft', 'PageUp'].includes(e.key))    goTo(state.page - 1);
    if (e.key === 'Home') goTo(1);
    if (e.key === 'End')  goTo(TOTAL);
    if (e.key === 't' || e.key === 'T') toggleSidebar();
    if (e.key === 'Escape') closeSidebarMobile();
  });

  let sx = null;                                                    // 모바일 스와이프
  let sy = null;
  // [수정] 한 손가락일 때만, 가로 이동이 세로보다 클 때만 넘김 (핀치 확대·세로 스크롤과 충돌 방지)
  $('stage').addEventListener('touchstart', e => {
    if (e.touches.length !== 1){ sx = null; return; }
    sx = e.touches[0].clientX; sy = e.touches[0].clientY;
  }, { passive: true });
  $('stage').addEventListener('touchend', e => {
    if (sx === null) return;
    const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; sx = null;
    const st = $('stage'), canScrollX = st.scrollWidth > st.clientWidth + 2;      // 확대되어 가로 스크롤 중이면 넘기지 않음
    if (!canScrollX && Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) goTo(state.page + (dx < 0 ? 1 : -1));
  });

  // [수정] 회전(가로/세로 전환) 포함 크기 변경 시 패널 상태·맞춤 재계산
  let rt; const onResize = () => {
    clearTimeout(rt);
    rt = setTimeout(() => {
      if (!isMobile()) body.classList.remove('sidebar-open');   // 태블릿→PC 폭으로 바뀌면 오버레이 상태 정리
      syncMenuBtn(); if (!state.zoom) applyZoom();
    }, 150);
  };
  window.addEventListener('resize', onResize);
  window.addEventListener('orientationchange', onResize);

  document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('.tabs button').forEach(x => x.classList.toggle('on', x === b));
    ['tocPane', 'searchPane'].forEach(id => $(id).hidden = id !== b.dataset.tab);
    if (b.dataset.tab === 'searchPane') $('searchInput').focus();
  }));
  $('searchForm').addEventListener('submit', e => { e.preventDefault(); search($('searchInput').value); });

  const setTheme = t => { document.documentElement.dataset.theme = t; $('themeBtn').textContent = t === 'dark' ? '☀️' : '🌙'; };
  setTheme(matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  $('themeBtn').addEventListener('click', () => setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'));

  /* =========================================================
     8. 시작 (#page=N 지원)
     ========================================================= */
  buildToc();
  syncMenuBtn();
  applyZoom();
  const m = location.hash.match(/page=(\d+)/);
  goTo(m ? +m[1] : 1);
})();
</script>
</body>
</html>
```

---

## 6. 배포 절차 (체크리스트)

1. [ ] zip 압축 해제 → `index.html` + `pages/` 확인 (`pages` 안에 바로 `p01.jpg`가 있어야 함, `pages/pages/` 금지)
2. [ ] 다운로드 파일명이 `index 5.html` 등으로 바뀌었으면 **`index.html`로 변경**
3. [ ] FTP(WinSCP·FileZilla) 전송 모드 **바이너리**(또는 자동)
4. [ ] `{{배포경로}}`에 **두 개 모두** 업로드 (기능 수정만이면 `index.html`만 덮어쓰기)
5. [ ] 브라우저에서 `{{접속URL}}pages/p01.jpg` 직접 열어 이미지 확인
6. [ ] `{{접속URL}}` 접속(**끝 `/` 포함**) → `Ctrl+F5`
7. [ ] F12 → **Console 탭**에 favicon 404 외 빨간 오류 없음 확인 (Elements 탭이 아님!)
8. [ ] PC: 목차 클릭·다음 버튼·확대·☰ 접기/펼치기·T키
9. [ ] 모바일: F12 → 기기 아이콘(Ctrl+Shift+M) → iPhone / iPad 가로·세로로 바꿔 가며 가로 넘침·버튼 줄바꿈 없는지, ☰ 오버레이·배경 탭 닫힘, 너비/한쪽 전환
10. [ ] 가능하면 실제 휴대폰(Safari·삼성 인터넷)에서 핀치 확대·스와이프·회전 확인

---

## 7. 트러블슈팅

| 증상 | 확인 순서 | 해결 |
|---|---|---|
| ⚠️ 경고가 뜨는데 Console이 깨끗함 | CSS에 `[hidden]{display:none !important}` 있는지 | 없으면 추가 (가장 흔한 원인) |
| ⚠️ 경고 + 표시된 URL이 `/RES/pages/...` | 주소 끝 `/` 누락 | `{{접속URL}}` 끝에 `/` 붙이기 |
| ⚠️ 경고 + `pages/p01.jpg` 직접 열어도 안 보임 | 업로드 위치·파일명 대소문자·FTP 모드 | 바이너리로 재업로드, 소문자 확인 |
| Console에 `Refused to load the image ... Content Security Policy` | 응답 헤더의 CSP | `img-src 'self'` 허용 확인 (폴더 방식은 보통 문제 없음) |
| 이전 화면 그대로 | 브라우저 캐시·파일명 | `Ctrl+F5`, `index 5.html` → `index.html` 변경 여부 |
| 흐림 | 변환 배율 | `SCALE=3`, `QUALITY=90` (원본 내 캡처 이미지 자체가 저해상도면 한계) |
| 검색 결과 0 | 이미지형 PDF | 목차 검색만 가능, 정상 |
| ☰ 눌러도 PC에서 패널이 안 접힘 | `body.sidebar-collapsed aside{width:0;flex-basis:0}` 규칙, `.aside-inner` 존재 | 템플릿 CSS 그대로 사용 |
| 태블릿 가로에서 패널이 본문을 차지 | `@media (max-width: 1024px)`와 `MOBILE_W` 값 | 둘 다 1024로 통일 |
| 휴대폰에서 버튼이 두 줄·제목 겹침 | `@media (max-width: 600px)` 블록, `.brand .title` 말줄임 | 템플릿 CSS 그대로 사용 |
| 확대하면 왼쪽이 잘림 | `.stage`가 `display:flex`인지 | `display:block` + `.page-card{margin:0 auto;width:max-content}` |
| 페이지가 화면보다 크거나 작게 맞춰짐 | `applyZoom`이 실제 padding을 읽는지, 맞춤 버튼 상태(너비/한쪽) | 템플릿 `applyZoom` 사용, 버튼으로 모드 전환 |
| 핀치 확대 중 페이지가 넘어감 | 스와이프 조건 | 템플릿의 한 손가락·가로 우세 조건 사용 |
| 회전 후 크기 이상 | `orientationchange` 리스너 | 템플릿 `onResize` 사용 |
| `favicon.ico 404` | — | 무시해도 됨 (원하면 favicon.ico 업로드) |

---

## 8. AI 작업 원칙 (결과물 품질 고정용)

1. **기존 결과물 수정 시**: 요청한 부분만 바꾸고 나머지는 유지, 바꾼 내용을 표로 보고. 새 코드 블록에는 `[추가]`/`[수정]` 주석 표시.
2. **원본 보관**: 작업 환경이 초기화될 수 있으므로 최종 코드는 이 지침서 5장을 원본으로 삼고, 기능 추가 시 지침서도 함께 갱신.
3. **추정과 확인 구분**: 실제 브라우저로 돌려본 것만 "확인함". 운영 서버 미접속·실기기 미확인·테스트 이미지 사용 등은 "확인 못 함".
4. **원인 단정 금지**: 사용자 화면·콘솔 근거 없이 서버 설정(CSP 등) 탓으로 단정하지 않는다.
5. **사용자에게 진단 요청 시**: "F12 → Console 탭"처럼 탭 이름까지 정확히.
6. **반응형 검증**: PC 1개 + 태블릿 2개(가로·세로) + 휴대폰 2개(390·360) 이상에서 수치(scrollWidth)와 스크린샷으로 확인. 수정 전·후 비교 스크린샷을 먼저 찍어 문제를 특정한다.
7. **저작권**: 본문을 텍스트로 재작성하지 않는다. 원본 페이지 이미지만 표시.
8. **출력 파일 다운로드명**이 `index 5.html`처럼 바뀔 수 있으니 이름 변경 안내 포함.

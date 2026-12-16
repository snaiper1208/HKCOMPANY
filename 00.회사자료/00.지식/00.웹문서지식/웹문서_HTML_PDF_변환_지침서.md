# 저장된 웹문서 → 연결형 HTML + PDF 변환 지침서 (범용)

> 기준일: 2026-12-14
> 어떤 작업 폴더든 `00.원본`에 저장한 웹문서를 넣으면, 같은 폴더의 `00.완성본`에 목차·이전/다음으로 연결된 HTML과 PDF를 만듭니다.
> 이 문서 하나로 같은 결과물을 다시 만들 수 있도록 요청 프롬프트, 폴더 규칙, 결과물 사양, 작업 절차, 검증 기준, 문제 해결 방법, 스크립트 전문을 모두 담았습니다.

---

## 0. 한눈에 보기

### 0-1. 고정 폴더 구조

작업 폴더의 이름과 위치는 매번 달라질 수 있습니다. **그 안의 `00.원본`과 `00.완성본` 두 폴더 이름만 고정**입니다.

```
<작업 폴더>/                 ← 이름·위치 자유 (예: 00.바이브코딩수익화, 03.노션강의, 01.사내교육자료 …)
├─ 00.원본/                  ← [고정·입력] 브라우저로 저장한 웹문서 (읽기만 함, 수정·삭제 안 함)
│   ├─ 문서제목A.html
│   ├─ 문서제목A_files/
│   └─ …
├─ 00.완성본/                ← [고정·출력] 스크립트가 만드는 결과물 (실행할 때마다 내용 전체 재생성)
│   ├─ index.html
│   ├─ 01_문서제목A.html …
│   ├─ assets/01 … assets/NN/
│   └─ <제목>_전체.pdf
└─ order.txt                 ← [선택] 순서·섹션 지정 파일 (없으면 자동 초안 생성)
```

### 0-2. 요약

| 구분 | 내용 |
|---|---|
| 입력 | `<작업 폴더>/00.원본/` — 브라우저 "다른 이름으로 저장 → 웹페이지, 전체"로 받은 `제목.html` + `제목_files/` (Oopy·Notion 등 사이트 저장본) |
| 출력 1 | `<작업 폴더>/00.완성본/index.html`(목차) + `NN_제목.html`(순서대로 이전/다음 연결) + `assets/NN/`(문서별 이미지·CSS) |
| 출력 2 | `<작업 폴더>/00.완성본/<제목>_전체.pdf` (A4, 표지·목차·책갈피·쪽번호, 목차 클릭 시 이동) |
| 순서 | `<작업 폴더>/order.txt` (없으면 파일 저장 시각 순 초안을 만들어 진행) |
| 제목 | 기본값은 작업 폴더 이름에서 앞 번호를 뺀 것 (`00.바이브코딩수익화` → `바이브코딩수익화`), `--title`로 지정 가능 |
| 도구 | Python 3.11+, PyMuPDF(`fitz`), Pillow(`--compress` 사용 시), Chrome 또는 Edge(헤드리스 인쇄) |

---

## 1. 재사용 프롬프트 (복사해서 사용)

`<…>` 부분만 바꿔서 씁니다. 작업 폴더만 알려 주면 `00.원본` / `00.완성본`은 자동으로 정해집니다.

### 1-1. 기본 프롬프트 — HTML + PDF 한 번에

```text
[작업 요청] 저장된 웹문서를 연결형 HTML과 PDF로 변환

지침서: <이 지침서의 전체 경로>  ← 먼저 끝까지 읽고 그대로 따를 것

작업 폴더: <작업 폴더 경로>
  - 입력: <작업 폴더>/00.원본  (저장한 .html + _files)
  - 출력: <작업 폴더>/00.완성본
묶음 제목: <제목>   (생략 시 작업 폴더 이름에서 앞 번호를 뺀 값)
문서 순서/섹션: <아래 중 택1>
  - <작업 폴더>/order.txt 사용
  - 직접 지정:
      # 섹션1
      문서제목A
      문서제목B
      # 섹션2
      ...
  - 자동: 문서 안의 "다음 문서" 링크 + 파일 저장 시각 + 제목 번호로 판단하고, 판단 근거를 보고
PDF: 만들기 / 만들지 않기,  용량 축소(--compress): 예 / 아니오

요구 결과:
1. index.html을 첫 화면(목차)으로, 모든 문서를 순서대로 이전/다음으로 연결
2. 스크립트를 제거한 오프라인 HTML, 이미지·CSS는 assets/NN/에 정리, 깨진 링크·이미지 0건
3. PDF는 표지·목차(시작 쪽 표기, 클릭 이동)·책갈피·쪽번호 포함 A4
4. 00.원본은 수정하지 말 것
5. 지침서 6장 검증 체크리스트를 모두 실행하고, 확인한 것과 확인하지 못한 것을 나눠 보고
```

### 1-2. 짧은 프롬프트 (지침서가 이미 익숙할 때)

```text
<지침서 경로> 지침서대로 <작업 폴더>의 00.원본을 00.완성본에 연결형 HTML + PDF로 만들어줘.
제목은 "<제목>", 순서는 <order.txt | 자동 판단 후 보고>. PDF는 --compress 적용.
```

### 1-3. 여러 작업 폴더를 한 번에

```text
<지침서 경로> 지침서대로 아래 작업 폴더들을 각각 변환해줘. 폴더마다 00.원본 → 00.완성본.
- <작업 폴더 1>  제목: <제목1>  순서: 자동
- <작업 폴더 2>  제목: <제목2>  순서: order.txt
결과는 폴더별로 표 하나로 정리해서 보고해줘.
```

### 1-4. 부분 작업 프롬프트

| 목적 | 프롬프트 |
|---|---|
| HTML만 | `<지침서> 지침서대로 <작업 폴더>를 HTML만 변환해줘. PDF는 만들지 마.` |
| PDF만(00.완성본 있음) | `<지침서> 4장대로 <작업 폴더>/00.완성본의 index.html 순서로 PDF를 만들어줘.` |
| 순서 변경 후 재생성 | `<작업 폴더>/order.txt를 아래처럼 바꾸고 지침서대로 HTML과 PDF를 다시 만들어줘: ...` |
| 원본 추가 후 재생성 | `<작업 폴더>/00.원본에 문서를 추가했어. order.txt에 넣을 위치를 제안하고, 확정되면 다시 만들어줘.` |
| PDF 용량 축소 | `<작업 폴더>의 PDF를 지침서 make_pdf.py --compress로 다시 만들어줘.` |

---

## 2. 입력 규칙

### 2-1. 00.원본 준비 방법

1. 브라우저에서 문서를 연 뒤 `Ctrl+S` → 형식 **"웹페이지, 전체"**로 저장합니다.
2. 저장 위치는 `<작업 폴더>/00.원본/`입니다. `제목.html`과 `제목_files/` 폴더가 함께 생깁니다.
3. 문서를 **보여 줄 순서대로 저장**하면 order.txt가 없어도 저장 시각 순으로 순서가 자동으로 잡힙니다.
4. 파일 이름은 바꾸지 않습니다. `_files` 폴더 이름은 반드시 `HTML 파일명(확장자 제외) + _files`여야 합니다.

- HTML 상단의 `<!-- saved from url=(NNNN)https://... -->` 주석에서 원래 주소를 읽어 문서 간 내부 링크를 로컬 파일로 바꿉니다. 이 주석이 없으면 내부 링크 변환만 빠지고 나머지는 정상 처리됩니다.

### 2-2. order.txt 형식 (`<작업 폴더>/order.txt`, UTF-8)

```text
# 섹션 이름          ← '#'으로 시작하면 섹션 제목 (목차·PDF 책갈피의 1단계)
문서 파일명(.html은 붙여도 되고 빼도 됨)
문서 파일명
# 다음 섹션
문서 파일명
```

- 적힌 순서가 곧 `01, 02, …` 번호이자 이전/다음 연결 순서입니다.
- 첫 `#` 줄보다 앞에 문서가 있으면 `문서` 섹션으로 묶입니다.
- order.txt에 없는 HTML은 결과에서 빠지고, 실행할 때 `[경고]`로 목록이 출력됩니다.
- order.txt에 있는데 00.원본에 없는 이름이 있으면 `[오류]`로 멈춥니다.
- order.txt가 없으면 **파일 저장 시각 순**으로 섹션 1개(`# 문서`)짜리 초안을 `<작업 폴더>/order.txt`에 만들고 그대로 진행합니다. 결과를 본 뒤 order.txt를 고쳐 다시 실행합니다.

### 2-3. 순서를 자동으로 판단할 때의 기준 (Claude 작업 시)

1. 각 HTML의 `saved from url`과 본문 안의 같은 사이트 링크를 대조해 "다음 문서" 연결 고리(예: 실습 1 → 2 → … → 12)를 찾습니다.
2. 연결 고리가 없는 문서는 파일 저장 시각 순서를 따릅니다(사용자가 보여 줄 순서대로 저장했다고 가정).
3. 제목의 번호·접두어(실습 N, Ch.N, N강, N주차 등)로 섹션을 묶고, 같은 접두어 안에서는 번호 순으로 정렬합니다(`10`이 `2`보다 앞에 오지 않도록 숫자로 비교).
4. 판단 결과를 `<작업 폴더>/order.txt`로 저장하고 스크립트에 넘깁니다.
5. **어떤 근거로 순서를 정했는지 반드시 보고**하고, 추정한 부분은 추정이라고 밝힙니다.

---

## 3. 결과물 사양 — HTML

### 3-1. 00.완성본 구성

```
<작업 폴더>/00.완성본/
├─ index.html                     ← 첫 화면(목차)
├─ 01_문서제목.html ~ NN_문서제목.html
├─ assets/01 ~ assets/NN/         ← 문서별 이미지·CSS (JS 제외)
└─ <제목>_전체.pdf                 ← 4장
```

- **파일명 규칙**: `NN_` + 제목에서 `( ) · . [ ] { } < > : " / \ | ? * # % &` 제거 + 공백은 `_`
  예) `실습 1. 클로드(Claude) 설치하기 (Mac·Windows)` → `03_실습_1_클로드Claude_설치하기_MacWindows.html`
- `00.완성본`은 실행할 때마다 **폴더는 남기고 안의 내용만 비운 뒤** 다시 만듭니다. 폴더 자체를 지우면 탐색기나 셸이 폴더를 열고 있을 때 실패하기 때문입니다. **00.완성본 안에 직접 넣어 둔 다른 파일도 지워지므로** 그 안에는 결과물만 둡니다.

### 3-2. index.html (목차)

- 제목(h1), "총 N개 문서 · 순서대로 이전/다음 버튼으로 이어서 볼 수 있습니다." 안내 문구
- "처음부터 보기 →" 버튼(01번 문서로 이동)
- 섹션별 `h2` + 번호가 이어지는 목록(`<ol start>`), 각 항목은 **제목(굵게) + 설명 90자**(원본 `meta description`)
- 노션풍 스타일: 배경 `#fbfbfa`, 글자 `#37352f`, 최대 폭 820px, 글꼴 `"Malgun Gothic"` 포함 시스템 글꼴
- `make_pdf.py`가 index.html의 `<h2>…</h2><ol>…</ol>`과 `<span class="t">` 구조를 읽어 PDF 목차를 만들기 때문에 **이 마크업 구조를 바꾸지 않습니다.**

### 3-3. 각 문서 페이지

| 항목 | 처리 |
|---|---|
| 스크립트 | `<script>`, JS preload `<link>`, `*.js.다운로드`/`*.js.download` 참조, `<noscript>` 모두 제거 → 서버 없이 HTML+CSS만으로 표시 |
| 저장 주석 | `<!-- saved from url=... -->` 제거 |
| 자원 경로 | `./제목_files/…` → `assets/NN/…` (공백, `%20`, URL 인코딩 변형 모두 처리) |
| 확장자 없는 파일 | 파일 앞부분 바이트로 형식 판별(PNG/JPEG/GIF/WEBP/AVIF/SVG) 후 확장자 추가 + HTML 참조도 수정. **특히 SVG는 확장자가 없으면 로컬에서 표시되지 않음** |
| 내부 링크 | 원본 사이트의 다른 문서 주소(전체 URL 또는 마지막 경로=페이지 ID) → `NN_제목.html` |
| 사이트 홈 링크 | `https://<사이트>/` → `index.html` |
| 외부 링크 | 그대로 둠 |
| 상단 바(고정) | `☰ 목차` · `← 이전` · `다음 →` · 오른쪽 `현재번호 / 전체`. 첫·마지막 문서는 해당 버튼 흐리게 비활성 |
| 하단 카드 | 이전/다음 문서 **제목이 적힌** 카드 버튼. 첫 문서는 "← 처음으로 / 목차", 마지막 문서는 "완료 / 목차로 돌아가기" |
| 기타 | Oopy 푸터 숨김(`.oopy-footer`) |

### 3-4. 알려진 한계 (보고 시 안내)

- 스크립트를 제거했기 때문에 노션의 "속성 N개 더 보기", 오른쪽 위 "복제" 버튼, 토글·탭처럼 스크립트로 동작하는 요소는 눌러도 반응하지 않습니다. 본문 열람에는 영향이 없습니다.
- 노션 계열 문서 첫 화면 상단의 큰 여백은 원본 커버 영역입니다.
- 원본 저장 시점에 화면에 펼쳐져 있지 않았던 내용(닫힌 토글 안 내용 등)은 저장본에 없을 수 있습니다. 이 경우 원본을 다시 저장해야 합니다.

---

## 4. 결과물 사양 — PDF

| 항목 | 사양 |
|---|---|
| 저장 위치 | `<작업 폴더>/00.완성본/<제목 공백→_>_전체.pdf` (`--name`으로 파일명 변경) |
| 용지/여백 | A4, 본문 여백 상16·좌우14·하18mm / 표지·목차 22·20mm |
| 1쪽 | 표지: 굵은 선 + 제목(40px) + "총 N개 문서 · 섹션1 · 섹션2 …" |
| 2쪽~ | 목차: 섹션 제목 행(굵게, 아래 두꺼운 선) + `번호 / 제목 / 시작 쪽` 표. **각 행 클릭 시 해당 쪽으로 이동** |
| 본문 | 문서마다 새 쪽에서 시작, index.html 순서 |
| 책갈피 | 1단계: 표지, 목차, 섹션 / 2단계: `01. 문서제목` |
| 쪽번호 | 표지 제외 모든 쪽 하단 가운데 `현재 / 전체`(회색 8pt) |
| 인쇄 CSS | 상단바·하단카드·노션 topbar·page-controls·Oopy 푸터 숨김 / 노션 스크롤 컨테이너(`.notion-app`, `.notion-frame`, `.notion-scroller` 등) `height:auto; overflow:visible; position:static` → **첫 화면만 인쇄되는 문제 방지** / 이미지·콜아웃·코드 블록 쪽 나눔 금지 / 제목 뒤 쪽 나눔 금지 / 배경색 인쇄 |
| 지연 로딩 | 인쇄용 임시 사본에서 `loading="lazy"` 제거 → 화면 밖 이미지 누락 방지 |
| 용량 축소 | `--compress`: **00.완성본은 그대로 두고** 임시 사본의 150KB 이상 이미지를 가로 최대 1400px·JPEG 품질 80으로 줄인 뒤 인쇄 (실측 예: 51.7MB → 26.2MB, 쪽수 동일) |

### 4-1. 생성 방식

1. 문서마다 인쇄 CSS를 넣은 임시 HTML(`__print_tmp.html`)을 **00.완성본과 같은 폴더**(압축 시 임시 사본 폴더)에 만들어 `assets/` 상대경로를 유지한 채 Chrome 헤드리스로 PDF 인쇄
2. 표지+목차 PDF를 먼저 만들어 쪽수를 확정 → 각 문서 시작 쪽 계산 → 시작 쪽을 넣어 표지+목차를 다시 생성(쪽수가 변하지 않았는지 확인)
3. PyMuPDF로 병합 → 책갈피(set_toc) → 목차 행 링크 → 쪽번호 → 저장(`garbage=4, deflate=True`)
4. 임시 HTML·임시 폴더 삭제 → 결과 PDF를 다시 열어 빈 쪽·렌더링 오류 검사

---

## 5. 작업 절차 (Claude 실행 순서)

1. **폴더 확인**
   - `<작업 폴더>/00.원본`이 있는지, 그 안의 `*.html`과 `*_files` 짝이 맞는지 확인합니다.
   - `00.원본`이 없고 작업 폴더 바로 아래에 HTML이 있으면, **임의로 옮기지 말고** 사용자에게 `00.원본`으로 옮겨도 되는지 묻습니다.
   - 파일 저장 시각, 각 HTML의 `saved from url`, 문서 간 내부 링크를 확인합니다.
2. **순서 확정**: 사용자가 준 order.txt/목록을 따르고, 없으면 2-3 기준으로 판단해 `<작업 폴더>/order.txt`를 만듭니다.
3. **스크립트 준비**: 8장의 `build_site.py`, `make_pdf.py`를 **작업용 임시 폴더(scratchpad)**에 저장합니다. 작업 폴더 안에는 두지 않습니다.
4. **HTML 생성**
   ```bash
   PYTHONIOENCODING=utf-8 python -I build_site.py "<작업 폴더>" --title "<제목>"
   # order.txt가 다른 위치에 있으면 --order "<경로>" 추가
   ```
5. **HTML 검증**: 스크립트 마지막 줄 `검증: 이상 없음` 확인 + 6장 체크리스트 HTML 항목.
6. **PDF 생성**
   ```bash
   PYTHONIOENCODING=utf-8 python -I make_pdf.py "<작업 폴더>" [--compress]
   ```
7. **PDF 검증**: 마지막 줄의 쪽수·용량·책갈피 수·빈 쪽·렌더링 오류 확인 + 표지·목차·본문 몇 쪽을 이미지로 렌더링해 직접 확인.
8. **보고**: 9장 형식대로.

### 5-1. 실행 메시지

| 메시지 | 의미 / 조치 |
|---|---|
| `[오류] 원본 폴더가 없습니다: …\00.원본` | 저장한 웹문서를 `00.원본`에 넣고 다시 실행 |
| `[오류] … 에 HTML 파일이 없습니다.` | `00.원본` 안이 비어 있음 |
| `[안내] 순서파일이 없어 저장 시각 순 초안을 만들었습니다` | 결과 확인 후 order.txt를 고쳐 다시 실행 |
| `[경고] order 파일에 없는 HTML(제외됨)` | 빠진 문서를 order.txt에 추가할지 확인 |
| `[오류] order 파일의 '…'에 해당하는 HTML이 없습니다.` | 제목 오타 또는 파일 이동. `00.원본` 파일명과 대조 |
| `검증: 문제 N건` | 아래 목록에 나온 파일·경로를 확인(7장) |
| `index.html 이 없습니다. build_site.py 를 먼저 실행하세요.` | PDF보다 HTML을 먼저 생성 |

---

## 6. 검증 체크리스트

### HTML
- [ ] `검증: 이상 없음` — 모든 `assets/…`·`NN_….html`·`index.html` 참조 파일이 실제로 있음, `<script` 0건
- [ ] 원본 사이트 내부 링크 잔존 0건: `grep -o 'href="https://<원본 사이트>[^"]*"' *.html`
- [ ] 생성된 HTML 수 = 문서 수 + 1(index.html)
- [ ] `00.원본` 파일 수가 실행 전과 같음(원본 무변경)
- [ ] Chrome 헤드리스로 index.html, 첫 문서, 중간 문서 1개 이상 캡처해 확인
  ```bash
  chrome --headless=new --disable-gpu --window-size=1200,1600 --screenshot="<scratch>/x.png" "file:///<작업 폴더>/00.완성본/index.html"
  ```
  - 상단 바(목차/이전/다음/번호), 본문, 이미지, 페이지 아이콘(SVG)이 보이는지
- [ ] 첫 문서의 "← 이전" 비활성, 마지막 문서의 "다음 →" 비활성 및 하단 "목차로 돌아가기"

### PDF
- [ ] 실행 결과 줄: `N쪽, N MB, 책갈피 (섹션 수 + 문서 수 + 2)개, 빈 쪽 없음, 렌더링 오류 0건`
- [ ] 문서별 쪽수 출력 중 내용이 긴데 1쪽만 나온 문서가 없는지(있으면 스크롤 컨테이너 문제, 7장)
- [ ] 표지, 목차, 첫 문서 첫 쪽, 중간 쪽 2~3개를 PyMuPDF로 렌더링해 확인
  ```python
  import fitz; d = fitz.open(pdf); d[pno].get_pixmap(dpi=55).save(png)
  ```
- [ ] 목차의 시작 쪽 번호와 실제 문서 시작 쪽 일치
- [ ] 임시 파일(`__print_tmp.html`)이 00.완성본에 남지 않음

---

## 7. 문제 해결 (실제로 겪은 문제와 해결)

| 증상 | 원인 | 해결 |
|---|---|---|
| 00.완성본 재생성 시 `PermissionError [WinError 32]` | 셸·탐색기·VS Code가 폴더를 열고 있어 폴더 삭제 불가 | 폴더는 두고 **내용만 삭제**(스크립트에 반영됨) |
| 페이지 아이콘 등 일부 이미지가 깨짐 | 확장자 없이 저장된 SVG(`image` 등)는 `file://`에서 표시되지 않음 | 바이트로 형식 판별 후 확장자 추가 + 참조 수정(스크립트에 반영됨) |
| PDF에 첫 화면만 인쇄됨 | 노션 레이아웃이 고정 높이 스크롤 컨테이너 | 인쇄 CSS로 `height:auto; overflow:visible; position:static`. 다른 사이트 저장본이면 해당 사이트의 스크롤 컨테이너 클래스를 찾아 `PRINT_CSS`에 추가 |
| PDF에서 아래쪽 이미지 누락 | `loading="lazy"` | 인쇄용 사본에서 제거 + `--virtual-time-budget=8000` |
| `doc.rewrite_images()`로 압축한 PDF에서 `cannot find ExtGState/XObject resource` 오류 다수 | Chrome이 만든 PDF 구조와 PyMuPDF 이미지 재작성 기능의 충돌 | **사용하지 않음.** 인쇄 전에 임시 사본 이미지를 Pillow로 줄이는 방식 사용(`--compress`) |
| `order 파일의 '…'에 해당하는 HTML이 없습니다` | 원본 파일 이동·이름 변경 또는 제목 오타 | `ls "<작업 폴더>/00.원본"`으로 실제 파일명 재확인 |
| 콘솔 한글 깨짐/인코딩 오류 | Windows 콘솔 기본 인코딩 | `PYTHONIOENCODING=utf-8` 지정 |
| Git Bash heredoc·인라인 코드 안의 `/tmp`, `/c/` 경로 미인식 | Git Bash 경로 변환은 명령 인자에만 적용 | 코드 안에서는 `C:/...` 형식을 쓰거나 경로를 인자로 전달 |
| Chrome을 못 찾음 | 설치 경로 차이 | Chrome·Edge 경로 후보를 순서대로 탐색(스크립트에 반영). 그래도 없으면 `CANDIDATES`에 경로 추가 |
| 노션이 아닌 사이트 저장본에서 상단 메뉴·푸터가 남음 | 사이트마다 클래스 이름이 다름 | 해당 요소 클래스를 확인해 `NAV_CSS`(HTML용)·`PRINT_CSS`(PDF용)의 숨김 목록에 추가 |

---

## 8. 스크립트 전문

두 스크립트 모두 인자로 **작업 폴더**를 받습니다(`00.원본`·`00.완성본` 경로를 넘겨도 상위 폴더를 작업 폴더로 인식). 수정 없이 그대로 저장해서 사용합니다.

### 8-1. build_site.py (HTML 변환)

```python
# -*- coding: utf-8 -*-
"""브라우저 '다른 이름으로 저장(웹페이지, 전체)'로 받은 HTML 조각들을
목차(index.html) + 이전/다음으로 연결된 오프라인 HTML 묶음으로 변환한다.

고정 폴더 구조(작업 폴더 이름은 무엇이든 가능):
  <작업폴더>/00.원본/    ← 입력: 제목.html + 제목_files/  (읽기만 함)
  <작업폴더>/00.완성본/  ← 출력: index.html, NN_제목.html, assets/
  <작업폴더>/order.txt   ← 순서·섹션 파일(없으면 저장 시각 순 초안 자동 생성)

사용법:
  python -I build_site.py <작업폴더> [--title "묶음 제목"] [--order <순서파일>]
  (작업폴더 대신 00.원본 폴더를 넘겨도 상위 폴더를 작업폴더로 인식)
"""
import argparse, html, os, re, shutil, sys, urllib.parse

SRC_NAME, OUT_NAME = "00.원본", "00.완성본"

ap = argparse.ArgumentParser()
ap.add_argument("work", help="작업 폴더(00.원본 이 들어 있는 폴더)")
ap.add_argument("--title", help="묶음 제목(기본: 작업 폴더명에서 앞 번호 제거)")
ap.add_argument("--order", help="순서 파일(기본: <작업폴더>/order.txt)")
a = ap.parse_args()

WORK = os.path.abspath(a.work)
if os.path.basename(WORK) in (SRC_NAME, OUT_NAME):
    WORK = os.path.dirname(WORK)
SRC = os.path.join(WORK, SRC_NAME)
OUT = os.path.join(WORK, OUT_NAME)
if not os.path.isdir(SRC):
    sys.exit(f"[오류] 원본 폴더가 없습니다: {SRC}\n  → 저장한 웹문서(.html + _files)를 '{SRC_NAME}' 폴더에 넣어 주세요.")
ORDER_FILE = os.path.abspath(a.order) if a.order else os.path.join(WORK, "order.txt")
TITLE = a.title or re.sub(r"^[\d.\s_-]+", "", os.path.basename(WORK)).strip() or "문서 모음"

# ---------------------------------------------------------------- 1. 순서 결정
htmls = [f for f in os.listdir(SRC) if f.lower().endswith((".html", ".htm"))
         and os.path.isfile(os.path.join(SRC, f))]
stems = {os.path.splitext(f)[0]: f for f in htmls}
if not htmls:
    sys.exit(f"[오류] {SRC} 에 HTML 파일이 없습니다.")

def read_order(path):
    secs, cur = [], None
    for line in open(path, encoding="utf-8-sig"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            cur = [line.lstrip("#").strip(), []]; secs.append(cur)
        else:
            if cur is None:
                cur = ["문서", []]; secs.append(cur)
            name = line[:-5] if line.endswith(".html") else line
            if name not in stems:
                sys.exit(f"[오류] order 파일의 '{name}'에 해당하는 HTML이 없습니다.")
            cur[1].append(name)
    return secs

if os.path.exists(ORDER_FILE):
    sections = read_order(ORDER_FILE)
    listed = {n for _, ns in sections for n in ns}
    missing = sorted(set(stems) - listed)
    if missing:
        print("[경고] order 파일에 없는 HTML(제외됨):", *missing, sep="\n  ")
else:
    by_time = sorted(stems, key=lambda s: os.path.getmtime(os.path.join(SRC, stems[s])))
    sections = [["문서", by_time]]
    with open(ORDER_FILE, "w", encoding="utf-8") as fp:
        fp.write("# 문서\n" + "\n".join(by_time) + "\n")
    print(f"[안내] 순서파일이 없어 저장 시각 순 초안을 만들었습니다: {ORDER_FILE}")

# ---------------------------------------------------------------- 2. 페이지 정보
def safe_name(i, title):
    t = re.sub(r'[()·.\[\]{}<>:"/\\|?*#%&]', "", title)
    t = re.sub(r"\s+", "_", t.strip())
    return f"{i:02d}_{t}.html"

pages, i = [], 0
for sec, names in sections:
    for name in names:
        i += 1
        raw = open(os.path.join(SRC, stems[name]), encoding="utf-8", errors="replace").read()
        m = re.search(r"saved from url=\(\d+\)(\S+?)\s*-->", raw)
        url = m.group(1) if m else ""
        d = re.search(r'<meta name="description" content="([^"]*)"', raw)
        pages.append(dict(i=i, sec=sec, title=name, stem=name, raw=raw, url=url,
                          file=safe_name(i, name),
                          desc=html.unescape(d.group(1)) if d else ""))
N = len(pages)
url2file = {}
roots = set()
for p in pages:
    if p["url"]:
        u = urllib.parse.urlsplit(p["url"])
        url2file[p["url"]] = p["file"]
        url2file[u.path.rstrip("/").rsplit("/", 1)[-1]] = p["file"]   # 마지막 경로(페이지 ID)
        roots.add(f"{u.scheme}://{u.netloc}/")

# ---------------------------------------------------------------- 3. 출력 폴더 초기화
os.makedirs(OUT, exist_ok=True)
for e in os.listdir(OUT):          # 폴더 자체는 남기고 내용만 비움(탐색기/셸이 잡고 있어도 OK)
    q = os.path.join(OUT, e)
    shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
os.makedirs(os.path.join(OUT, "assets"))

FONT = '-apple-system,BlinkMacSystemFont,"Segoe UI","Malgun Gothic",sans-serif'
NAV_CSS = f"""
<style id="course-nav-style">
.cn-bar{{position:sticky;top:0;z-index:9999;display:flex;align-items:center;gap:8px;padding:10px 16px;background:#fff;border-bottom:1px solid #e5e5e5;font:14px/1.4 {FONT}}}
.cn-bar a{{color:#37352f;text-decoration:none;padding:6px 10px;border-radius:6px;white-space:nowrap}}
.cn-bar a:hover{{background:#f1f1ef}}
.cn-bar .cn-pos{{margin-left:auto;color:#787774;white-space:nowrap}}
.cn-bar .cn-dis{{color:#c7c7c5;padding:6px 10px}}
.cn-foot{{max-width:900px;margin:48px auto 64px;padding:0 16px;display:flex;gap:12px;font:15px/1.4 {FONT}}}
.cn-foot a{{flex:1;display:block;padding:16px;border:1px solid #e5e5e5;border-radius:8px;color:#37352f;text-decoration:none}}
.cn-foot a:hover{{background:#f7f7f5}}
.cn-foot small{{display:block;color:#787774;margin-bottom:4px}}
.cn-foot .cn-next{{text-align:right}}
.oopy-footer,[class*="oopy-footer"]{{display:none!important}}
</style>
"""

def nav(p, prev, nxt):
    e = html.escape
    pv = f'<a href="{prev["file"]}">← 이전</a>' if prev else '<span class="cn-dis">← 이전</span>'
    nx = f'<a href="{nxt["file"]}">다음 →</a>' if nxt else '<span class="cn-dis">다음 →</span>'
    top = f'<div class="cn-bar"><a href="index.html">☰ 목차</a>{pv}{nx}<span class="cn-pos">{p["i"]} / {N}</span></div>'
    foot = '<div class="cn-foot">'
    foot += (f'<a href="{prev["file"]}"><small>← 이전</small>{e(prev["title"])}</a>' if prev
             else '<a href="index.html"><small>← 처음으로</small>목차</a>')
    foot += (f'<a class="cn-next" href="{nxt["file"]}"><small>다음 →</small>{e(nxt["title"])}</a>' if nxt
             else '<a class="cn-next" href="index.html"><small>완료</small>목차로 돌아가기</a>')
    return top, foot + "</div>"

KNOWN_EXT = r"\.(webp|png|jpe?g|gif|svg|avif|bmp|ico|css|woff2?|ttf|otf|eot|mp4|webm|mp3|pdf)$"

def sniff_ext(path):
    head = open(path, "rb").read(512)
    if head.startswith(b"\x89PNG"): return ".png"
    if head.startswith(b"\xff\xd8"): return ".jpg"
    if head.startswith(b"GIF8"): return ".gif"
    if head[8:12] == b"WEBP": return ".webp"
    if head[4:12] in (b"ftypavif", b"ftypavis"): return ".avif"
    if b"<svg" in head.lower(): return ".svg"
    return ""

# ---------------------------------------------------------------- 4. 페이지 변환
for k, p in enumerate(pages):
    raw = p.pop("raw")
    fdir_name = p["stem"] + "_files"
    fdir = os.path.join(SRC, fdir_name)
    tag = f"assets/{p['i']:02d}"
    adir = os.path.join(OUT, tag)
    os.makedirs(adir)
    renames = {}
    if os.path.isdir(fdir):
        for f in os.listdir(fdir):
            if re.search(r"\.js(\.다운로드|\.download)?$", f, re.I):   # 스크립트 제외
                continue
            src_f = os.path.join(fdir, f)
            if not os.path.isfile(src_f):
                continue
            dst = f
            if not re.search(KNOWN_EXT, f, re.I):                   # 확장자 없는 이미지 보정
                ext = sniff_ext(src_f)
                if ext:
                    dst = f + ext; renames[f] = dst
            shutil.copy2(src_f, os.path.join(adir, dst))
    # 스크립트 / JS preload / noscript / 저장 주석 제거
    raw = re.sub(r"<!-- saved from url=.*?-->\s*", "", raw)
    raw = re.sub(r"<script\b[^>]*>.*?</script>", "", raw, flags=re.S | re.I)
    raw = re.sub(r"<script\b[^>]*/>", "", raw, flags=re.I)
    raw = re.sub(r'<link[^>]*rel="(?:preload|modulepreload)"[^>]*as="script"[^>]*>', "", raw)
    raw = re.sub(r'<link[^>]*\.js(?:\.다운로드|\.download)?"[^>]*>', "", raw)
    raw = re.sub(r"<noscript\b[^>]*>.*?</noscript>", "", raw, flags=re.S | re.I)
    # 자원 경로: ./<이름>_files/ -> assets/NN/
    for v in {fdir_name, urllib.parse.quote(fdir_name), fdir_name.replace(" ", "%20")}:
        raw = raw.replace("./" + v + "/", tag + "/").replace(v + "/", tag + "/")
    for old, new in renames.items():
        for o in {old, urllib.parse.quote(old)}:
            raw = re.sub(re.escape(f"{tag}/{o}") + r"""(?=["')\s&])""", f"{tag}/{new}", raw)
    # 내부 링크 -> 로컬 파일, 사이트 루트 -> index.html
    def relink(m):
        u = html.unescape(m.group(1))
        base = re.split(r"[?#]", u)[0]
        if base in url2file:
            return f'href="{url2file[base]}"'
        if base in roots:
            return 'href="index.html"'
        last = base.rstrip("/").rsplit("/", 1)[-1]
        if any(base.startswith(r) for r in roots) and last in url2file:
            return f'href="{url2file[last]}"'
        return m.group(0)
    raw = re.sub(r'href="(https?://[^"]+)"', relink, raw)
    # 내비게이션 삽입
    prev = pages[k - 1] if k > 0 else None
    nxt = pages[k + 1] if k + 1 < N else None
    top, foot = nav(p, prev, nxt)
    raw = raw.replace("</head>", NAV_CSS + "</head>", 1) if "</head>" in raw else NAV_CSS + raw
    raw = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + top, raw, count=1)
    raw = raw.replace("</body>", foot + "</body>", 1) if "</body>" in raw else raw + foot
    open(os.path.join(OUT, p["file"]), "w", encoding="utf-8").write(raw)

# ---------------------------------------------------------------- 5. index.html
items = ""
for sec, _ in sections:
    ps = [p for p in pages if p["sec"] == sec]
    if not ps:
        continue
    items += f'<h2>{html.escape(sec)}</h2><ol start="{ps[0]["i"]}">'
    for p in ps:
        d = p["desc"]; d = html.escape(d[:90] + ("…" if len(d) > 90 else ""))
        items += (f'<li><a href="{p["file"]}"><span class="t">{html.escape(p["title"])}</span>'
                  f'<span class="d">{d}</span></a></li>')
    items += "</ol>"
sec_names = " · ".join(html.escape(s) for s, ns in sections if ns)
index = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(TITLE)} - 목차</title>
<style>
body{{margin:0;background:#fbfbfa;color:#37352f;font:16px/1.6 {FONT}}}
main{{max-width:820px;margin:0 auto;padding:56px 20px 80px}}
h1{{font-size:32px;margin:0 0 8px}}
.sub{{color:#787774;margin:0 0 28px}}
.start{{display:inline-block;background:#37352f;color:#fff;text-decoration:none;padding:10px 20px;border-radius:8px;margin-bottom:24px}}
.start:hover{{background:#000}}
h2{{font-size:18px;margin:36px 0 10px;padding-bottom:6px;border-bottom:1px solid #e5e5e5}}
ol{{margin:0;padding-left:28px}} li{{margin:4px 0}} li::marker{{color:#9b9a97}}
li a{{display:block;padding:8px 10px;border-radius:6px;color:inherit;text-decoration:none}}
li a:hover{{background:#f1f1ef}}
.t{{display:block;font-weight:600}} .d{{display:block;font-size:13px;color:#787774}}
</style></head>
<body><main>
<h1>{html.escape(TITLE)}</h1>
<p class="sub" data-sections="{sec_names}">총 {N}개 문서 · 순서대로 이전/다음 버튼으로 이어서 볼 수 있습니다.</p>
<a class="start" href="{pages[0]['file']}">처음부터 보기 →</a>
{items}
</main></body></html>
"""
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)

# ---------------------------------------------------------------- 6. 검증
bad = []
for f in [p["file"] for p in pages] + ["index.html"]:
    s = open(os.path.join(OUT, f), encoding="utf-8").read()
    for u in re.findall(r'(?:src|href)="((?:assets/|\d\d_)[^"]+|index\.html)"', s):
        path = urllib.parse.unquote(html.unescape(u))
        if not os.path.exists(os.path.join(OUT, path)):
            bad.append((f, u))
    if "<script" in s.lower():
        bad.append((f, "<script 남음"))
for p in pages:
    print(f'{p["i"]:2d}  [{p["sec"]}]  {p["file"]}')
print(f"\n출력: {OUT}")
print("검증: 이상 없음" if not bad else f"검증: 문제 {len(bad)}건", *bad[:20], sep="\n  ")
```

### 8-2. make_pdf.py (PDF 생성)

```python
# -*- coding: utf-8 -*-
"""build_site.py 로 만든 <작업폴더>/00.완성본 (index.html + NN_*.html)을
표지·목차·책갈피·쪽번호가 있는 A4 PDF 한 권으로 만들어 00.완성본 안에 저장한다.

사용법:
  python -I make_pdf.py <작업폴더> [--title "제목"] [--name 파일명.pdf] [--compress]
  (작업폴더 대신 00.완성본 폴더를 넘겨도 됨)

필요: Chrome 또는 Edge, PyMuPDF(pip install pymupdf)
"""
import argparse, html, os, re, shutil, subprocess, tempfile
import fitz

ap = argparse.ArgumentParser()
ap.add_argument("work", help="작업 폴더(00.완성본 이 들어 있는 폴더) 또는 00.완성본 폴더")
ap.add_argument("--title")
ap.add_argument("--name")
ap.add_argument("--compress", action="store_true", help="인쇄용 임시 사본의 이미지를 축소·JPEG 변환(용량 축소)")
a = ap.parse_args()

OUT = os.path.abspath(a.work)
if os.path.basename(OUT) != "00.완성본":
    OUT = os.path.join(OUT, "00.완성본")
assert os.path.exists(os.path.join(OUT, "index.html")), f"{OUT}/index.html 이 없습니다. build_site.py 를 먼저 실행하세요."
idx = open(os.path.join(OUT, "index.html"), encoding="utf-8").read()
TITLE = a.title or html.unescape(re.search(r"<h1>(.*?)</h1>", idx).group(1))
PDF_NAME = a.name or re.sub(r"\s+", "_", TITLE) + "_전체.pdf"

CANDIDATES = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
CHROME = next((c for c in CANDIDATES if os.path.exists(c)), None) or shutil.which("chrome") \
         or shutil.which("google-chrome") or shutil.which("msedge")
assert CHROME, "Chrome/Edge 실행 파일을 찾지 못했습니다."

PRINT_CSS = """
<style id="print-css">
@page{size:A4;margin:16mm 14mm 18mm 14mm}
html,body{background:#fff!important}
.cn-bar,.cn-foot,.notion-topbar,.notion-page-controls,.oopy-footer,[class*="oopy-footer"]{display:none!important}
html,body,#__next,.notion-app,.notion-app-inner,.notion-frame,.notion-scroller,.notion-cursor-listener{
  height:auto!important;min-height:0!important;max-height:none!important;overflow:visible!important;position:static!important}
.notion-page-content{padding-bottom:0!important}
img{break-inside:avoid;page-break-inside:avoid}
.notion-image-block,.notion-callout-block,.notion-code-block{break-inside:avoid;page-break-inside:avoid}
.notion-header-block,.notion-sub_header-block,.notion-sub_sub_header-block{break-after:avoid;page-break-after:avoid}
*{-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important}
</style>
"""

def chrome_pdf(src_html, dst_pdf):
    url = "file:///" + os.path.abspath(src_html).replace("\\", "/")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=8000",
                    f"--print-to-pdf={dst_pdf}", url],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)

# 목차 구조는 index.html 에서 읽는다
sections = []
for name, body in re.findall(r"<h2>(.*?)</h2><ol[^>]*>(.*?)</ol>", idx, re.S):
    items = re.findall(r'<a href="([^"]+)"><span class="t">(.*?)</span>', body)
    sections.append((html.unescape(name), [(f, html.unescape(t)) for f, t in items]))
pages = [(s, f, t) for s, items in sections for f, t in items]

TMP = tempfile.mkdtemp(prefix="mkpdf_")
SRC_DIR = OUT
if a.compress:
    # 완성본은 건드리지 않고, 임시 사본의 이미지만 축소(가로 최대 1400px, JPEG 품질 80)
    from PIL import Image
    SRC_DIR = os.path.join(TMP, "site")
    shutil.copytree(OUT, SRC_DIR, ignore=shutil.ignore_patterns("*.pdf"))
    for root, _, files in os.walk(os.path.join(SRC_DIR, "assets")):
        for f in files:
            fp = os.path.join(root, f)
            if os.path.getsize(fp) < 150_000 or f.lower().endswith((".svg", ".css", ".gif")):
                continue
            try:
                im = Image.open(fp)
                if getattr(im, "is_animated", False):
                    continue
                if im.width > 1400:
                    im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
                if im.mode in ("RGBA", "LA", "P"):
                    im = im.convert("RGBA"); bg = Image.new("RGB", im.size, "white")
                    bg.paste(im, mask=im.split()[-1]); im = bg
                im.convert("RGB").save(fp, "JPEG", quality=80, optimize=True)  # 파일명 유지(브라우저가 내용으로 판별)
            except Exception:
                pass
tmp_html = os.path.join(SRC_DIR, "__print_tmp.html")   # 상대경로(assets/) 유지를 위해 같은 폴더에 임시 생성
parts = []
try:
    # 1) 문서별 PDF
    for n, (sec, f, title) in enumerate(pages, 1):
        raw = open(os.path.join(SRC_DIR, f), encoding="utf-8").read()
        raw = raw.replace(' loading="lazy"', "")           # 지연 로딩 이미지 누락 방지
        raw = raw.replace("</head>", PRINT_CSS + "</head>", 1)
        open(tmp_html, "w", encoding="utf-8").write(raw)
        dst = os.path.join(TMP, f"p{n:02d}.pdf")
        chrome_pdf(tmp_html, dst)
        parts.append(dst)
        print(f"{n:2d}  {fitz.open(dst).page_count:3d}쪽  {title}", flush=True)
    os.remove(tmp_html)
    counts = [fitz.open(p).page_count for p in parts]

    # 2) 표지 + 목차 (2회 생성: 목차 쪽수 확정 후 시작 쪽 기입)
    sub = " · ".join(s for s, _ in sections)
    def front(starts):
        rows, k = "", 0
        for s, items in sections:
            rows += f'<tr class="sec"><td colspan="3">{html.escape(s)}</td></tr>'
            for f, t in items:
                pg = starts[k] if starts else ""
                rows += f'<tr><td class="no">{k+1:02d}</td><td class="tt">{html.escape(t)}</td><td class="pg">{pg}</td></tr>'
                k += 1
        return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><style>
@page{{size:A4;margin:22mm 20mm}}
body{{font-family:"Malgun Gothic","Apple SD Gothic Neo",sans-serif;color:#37352f;margin:0}}
.cover{{height:250mm;display:flex;flex-direction:column;justify-content:center;page-break-after:always}}
.cover h1{{font-size:40px;margin:0 0 12px}} .cover p{{font-size:16px;color:#787774;margin:0}}
.cover .line{{width:64px;height:4px;background:#37352f;margin:0 0 28px}}
h2{{font-size:24px;margin:0 0 18px}}
table{{width:100%;border-collapse:collapse;font-size:13.5px}}
td{{padding:7px 4px;border-bottom:1px solid #eee}}
tr.sec td{{font-weight:700;font-size:15px;padding-top:18px;border-bottom:2px solid #37352f}}
tr{{break-inside:avoid}} .no{{width:34px;color:#9b9a97}} .pg{{width:40px;text-align:right;color:#787774}}
</style></head><body>
<section class="cover"><div class="line"></div><h1>{html.escape(TITLE)}</h1>
<p>총 {len(pages)}개 문서 · {html.escape(sub)}</p></section>
<h2>목차</h2><table>{rows}</table></body></html>"""
    fh, fp = os.path.join(TMP, "front.html"), os.path.join(TMP, "front.pdf")
    open(fh, "w", encoding="utf-8").write(front(None)); chrome_pdf(fh, fp)
    front_n = fitz.open(fp).page_count
    starts, cur = [], front_n + 1
    for c in counts:
        starts.append(cur); cur += c
    open(fh, "w", encoding="utf-8").write(front(starts)); chrome_pdf(fh, fp)
    assert fitz.open(fp).page_count == front_n, "목차 쪽수가 바뀌었습니다"

    # 3) 병합 + 책갈피 + 목차 링크 + 쪽번호
    doc = fitz.open()
    doc.insert_pdf(fitz.open(fp))
    for p in parts:
        doc.insert_pdf(fitz.open(p))
    toc, k = [[1, "표지", 1], [1, "목차", 2]], 0
    for s, items in sections:
        toc.append([1, s, starts[k]])
        for f, t in items:
            toc.append([2, f"{k+1:02d}. {t}", starts[k]]); k += 1
    doc.set_toc(toc)
    for pno in range(1, front_n):
        page = doc[pno]
        for i, (_, _, t) in enumerate(pages):
            hits = page.search_for(t[:20])
            if hits:
                r = hits[0]
                page.insert_link({"kind": fitz.LINK_GOTO, "page": starts[i] - 1,
                                  "from": fitz.Rect(page.rect.x0 + 40, r.y0 - 3, page.rect.x1 - 40, r.y1 + 3)})
    total = doc.page_count
    for pno in range(1, total):
        page = doc[pno]
        txt = f"{pno+1} / {total}"
        w = fitz.get_text_length(txt, fontname="helv", fontsize=8)
        page.insert_text(((page.rect.width - w) / 2, page.rect.height - 22), txt,
                         fontname="helv", fontsize=8, color=(0.55, 0.55, 0.55))
    doc.set_metadata({"title": TITLE})
    dst = os.path.join(OUT, PDF_NAME)
    doc.save(dst, garbage=4, deflate=True)

    # 4) 검증
    d2 = fitz.open(dst)
    fitz.TOOLS.reset_mupdf_warnings()
    for pg in d2:
        pg.get_pixmap(dpi=20)
    warn = fitz.TOOLS.mupdf_warnings().count("error")
    blank = [i + 1 for i in range(d2.page_count) if not d2[i].get_text().strip() and not d2[i].get_images()]
    print(f"\n저장: {dst}\n{d2.page_count}쪽, {os.path.getsize(dst)/1e6:.1f}MB, 책갈피 {len(d2.get_toc())}개, 빈 쪽 {blank or '없음'}, 렌더링 오류 {warn}건")
finally:
    if os.path.exists(tmp_html):
        os.remove(tmp_html)
    shutil.rmtree(TMP, ignore_errors=True)
```

---

## 9. 보고 형식

결론부터, 간결한 업무 문체로 다음 순서로 보고합니다.

1. **결과**: 작업 폴더, 생성 위치(`00.완성본`), HTML 파일 수, PDF 쪽수·용량 (파일은 클릭 가능한 링크로)
2. **구성**: 폴더 트리, 순서(섹션별 번호 범위)
3. **연결 방식**: 상단 바, 하단 카드, 내부 링크 변환 결과
4. **검증한 것**: 6장 체크리스트 중 실제 실행한 항목과 결과(수치)
5. **확인 필요**: 추정으로 정한 순서와 그 근거, 동작하지 않는 요소(3-4), 용량 등
6. **재생성 방법**: order.txt 위치와 실행 명령

여러 작업 폴더를 처리했다면 `작업 폴더 | 문서 수 | HTML | PDF 쪽수·용량 | 검증 결과 | 확인 필요` 표로 정리합니다.

---

## 부록. 적용 예시

### 예시 order.txt (00.바이브코딩수익화, 21개 문서·3개 섹션)

- 순서 근거: 실습 1→12는 문서 안 "다음 실습" 링크로 확인, 나머지는 파일 저장 시각 순
- 결과: HTML 22개, PDF 129쪽(압축 전 51.7MB / `--compress` 시 26.2MB)

```text
# 기초 세팅
클로드코드 초기 세팅법
바이브코딩 자동화의 모든 것
# 실습
실습 1. 클로드(Claude) 설치하기 (Mac·Windows)
실습 2. ego lite 브라우저 설치하기 (Mac·Windows)
실습 3. AI로 네이버 블로그 글 쓰고 발행하기
실습 4. AI로 인스타그램 카드뉴스 만들고 발행하기
실습 5. 인스타그램 DM 답장하고 스레드 글 올리기
실습 6. 유튜브 썸네일과 기획안 만들기
실습 7. 여행 최저가 항공권과 숙소 찾기
실습 8. 쿠팡 상품 소싱하기
실습 9. 포트폴리오 홈페이지 만들기
실습 10. 포트폴리오에 모션그래픽 넣기
실습 11. 유튜브 영상을 프리미어로 재편집하기
실습 12. 카카오톡 답장 맡기기
# 수익화
바이브코딩 수익화의 3가지 유형
콘텐츠 제작 수익화
아이디어로 서비스 만들어서 무자본 창업하기
사업자 활용 방법
나도 이제 개발자
바이브코딩 수익화 로드맵 만들기
홈페이지 제작 프롬프트
```

### 검증에 사용한 경우

| 경우 | 결과 |
|---|---|
| 임의 이름 작업 폴더(`03.임의 작업폴더`), order.txt 없음, 문서 3개 | order.txt 초안 자동 생성, 제목 `임의 작업폴더`, HTML 검증 이상 없음, PDF 13쪽·렌더링 오류 0건 |
| `00.원본` 경로를 직접 넘김 + `<작업 폴더>/order.txt` 자동 사용, 문서 21개 | HTML 검증 이상 없음, PDF 129쪽·26.2MB(`--compress`)·책갈피 26개·렌더링 오류 0건 |
| `00.원본`이 없는 폴더 | `[오류] 원본 폴더가 없습니다` 출력 후 중단(exit 1) |

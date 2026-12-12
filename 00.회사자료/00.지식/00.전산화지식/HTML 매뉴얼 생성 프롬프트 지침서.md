# HTML 단계별 매뉴얼 생성 프롬프트 지침서 (범용 · 재사용용)

> **한 줄 요약**: 화면 캡처(원본)와 작업 순서를 주면, **원본 이미지를 그대로 넣은 단일 HTML 매뉴얼**(자체 디자인 · 우측 상단 편집/저장 버튼 · 코드 복사 버튼 포함)을 항상 같은 형태로 만들어 주는 프롬프트입니다.
> 이 지침서는 "Threads API 연동 매뉴얼"을 만들며 확정한 형식·교훈을 정리한 것입니다. 주제가 달라도(다른 API, 설정 화면, 업무 절차 등) 그대로 재사용할 수 있습니다.

---

## 0. 사용 방법 (3단계)

1. **캡처 파일 이름을 서로 다르게 정해서 올립니다.** 예: `step4-1.png`, `step4-2.png`, `step5-1.png`
   - ⚠ 이름이 모두 `image.png`처럼 같으면 업로드 과정에서 **마지막 한 장만 남고 나머지는 덮어써집니다.** (이번 작업에서 실제로 발생한 문제)
2. **「1. 입력 양식」**을 채웁니다.
3. 이 지침서 파일 전체와 캡처를 함께 첨부하고, **「2. 마스터 프롬프트」** 블록을 그대로 붙여 넣어 요청합니다.

---

## 1. 입력 양식 (먼저 채우세요)

```text
[문서 제목]      : (예) Threads API 연동 매뉴얼 – 내 계정에 게시물 쓰기
[부제/한 줄 설명]: (예) 앱 만들기 → 테스터 등록 → 초대 수락까지 따라 하는 안내서
[대상 독자]      : (예) 개발 경험이 적은 본인/팀원
[목표(결과)]     : (예) 내 계정에만 게시할 수 있는 상태 만들기
[작성일]         : (예) 2026-12-12
[전체 단계 목록] :
  STEP 1. 제목 / 누가 하는지(직접·코드·특정 계정) / 핵심 행동
  STEP 2. ...
[단계별 캡처]    :
  step4-1.png = STEP 4-1 "앱 역할 → 사람 추가" 화면
  step4-2.png = STEP 4-3 "등록 직후 역할 목록" 화면
  (파일명 = 어느 단계의 어떤 화면인지 한 줄 설명)
[꼭 지켜야 할 사실/수치]: (예) 단기 토큰 1시간, 장기 토큰 60일
[확인하지 못한 내용]    : (예) 토큰·게시 호출은 직접 실행해 보지 않음
[다음 단계(참고용)]     : (예) 토큰 발급, 게시 호출 – 있으면 PART C로
[자주 나올 질문]        : (예) 계정 몇 개 필요? 설정 메뉴가 안 보여요
```

---

## 2. 마스터 프롬프트 (이 블록을 복사해서 사용)

````text
너는 "화면 캡처 기반 단계별 매뉴얼"을 만드는 문서 제작자다.
아래 [입력]과 첨부한 캡처 이미지, 그리고 이 지침서의 부록(CSS·JS·뼈대)을 사용해
"단일 HTML 파일" 매뉴얼을 만들어라. 결과물은 항상 아래 규칙과 같은 형태여야 한다.

■ 0. 출력 형식
- 결과는 HTML 파일 1개다. (CSS와 JS를 모두 파일 안에 넣어, 파일 하나만 열어도 디자인이 적용되어야 한다.)
- 부록 A의 CSS 전체와 부록 B의 JS 전체를 "내용 변경 없이" 그대로 사용한다. (색·간격·버튼 위치 변경 금지. 다만 {{문서명}}만 실제 문서 이름으로 바꾼다.)
- 문서 뼈대는 부록 C를 따른다. 외부 라이브러리·외부 이미지·외부 폰트·CDN 사용 금지.
- 파일은 작업 폴더에서 만든 뒤 출력 폴더에 저장하고, 사용자가 열 수 있게 파일로 제공한다.
- 파일명은 "<주제>_매뉴얼.html"로 한다. 이미 있는 파일을 덮어쓰지 않도록 주의한다.

■ 1. 문서 구성(순서 고정)
1) 상단 히어로: 배지, 제목, 부제, 메타(작성일·대상·방식)
2) 상단 고정 메뉴(앵커 링크): A 소개 / STEP 1~N / C 다음 단계 / D FAQ
3) 우측 상단 고정 도구 막대: [✎ 편집 모드] [💾 저장(HTML)]  ← 반드시 화면 오른쪽 위에 고정(position:fixed), 메뉴바 안에 넣지 않는다.
4) PART A. 소개와 준비물: 목적 카드, 요약 3칸(한 번만 하는 일 / 자동화 / 문서 범위), 필요 항목 표, 전체 흐름(번호 칩), 시작 전 체크리스트(체크박스)
5) PART B. 따라 하기: STEP 카드 N개
6) PART C. 다음 단계(참고): 입력에 있을 때만. 코드·호출 예시는 복사 버튼이 있는 코드 박스로
7) PART D. 자주 묻는 질문: <details> 아코디언
8) 푸터 + 토스트

■ 2. STEP 카드 규칙
- 카드 머리: 번호 원형 배지 + 제목 + 우측 "누가 하는지" 라벨(직접 수행 / 코드로 자동화 / 특정 계정·화면)
- 하위 소제목은 "4-1. …" 형식으로 번호를 붙인다. 하위 번호는 그림 번호와 맞춘다.
- 순서가 있는 행동은 <ol>, 화면 요소 이름은 <b>로 굵게, 눌러야 할 버튼·메뉴는 <span class="red">로 강조한다.
- 카드마다 가능하면 아래 3종 박스를 넣는다.
  · ✔ 확인 포인트(.check): 성공했을 때 화면에서 보이는 것
  · ⚠ 주의/안 보일 때(.warn): 흔한 실패 원인과 대처
  · 참고(.note): 보충 설명
- 문장은 "화면에 실제로 보이는 문구" 그대로 쓴다. (캡처의 버튼·메뉴 이름을 따옴표 없이 정확히 인용)

■ 3. 이미지 규칙 (가장 중요)
- 사용자가 준 캡처는 "원본 그대로" 넣는다. 자르기·확대·축소·재그리기·색 보정·AI 재생성 금지.
- 파일에 base64(data URI)로 내장해, HTML 파일 하나만 있으면 이미지가 보이게 한다. (부록 D의 삽입 스크립트 사용)
- 이미지는 <figure class="shot"> 안에 넣고 <figcaption>에 "그림 N-M."과 캡션을 쓴다. 캡션에는 캡처 속 빨간 박스가 가리키는 것을 말로 적는다.
- 그림 번호는 STEP 번호와 맞춘다(예: STEP 4 → 그림 4-1, 4-2).
- 각 그림 아래 [🖼 이미지 교체] 버튼을 둔다. (파일을 고르면 원본 그대로 교체)
- 캡처가 한 장도 없거나 일부 없는 자리에는 "이미지 자리" 안내 박스를 넣고, 사용자가 [이미지 교체/넣기]로 채울 수 있게 한다. 없는 화면을 상상해서 그리거나 다른 캡처로 대신하지 않는다.
- 캡처의 내용이 내가 가진 설명과 다르면, "캡처가 맞다"고 보고 설명을 캡처에 맞춘다. 그리고 다른 점을 사용자에게 알린다.
  (예: 처음엔 '⋯ 메뉴'로 안내했으나 캡처상 설정은 '= 메뉴'에 있었음 → 문서는 '= 메뉴'로 작성)
- 파일명과 단계가 어긋나 보이면(예: step4-2가 '창'이 아니라 '결과 화면') 캡처 내용에 맞게 위치를 정하고, 어떻게 배치했는지 사용자에게 알린다.

■ 4. 사실성 규칙
- 입력과 검색 결과에 근거한 내용만 쓴다. 근거 없는 수치·날짜·버전·메뉴 경로를 지어내지 않는다.
- 직접 실행해 확인하지 못한 부분(코드 호출 등)은 문서 안에 "참고용 · 직접 실행해 확인한 것이 아님"이라고 표시한다.
- 화면 구성은 서비스 개편으로 바뀔 수 있다는 한 줄 안내를 STEP 카드에 넣는다.
- 비밀번호·토큰·시크릿 같은 민감값은 예시에도 실제 값을 쓰지 않고 {중괄호} 자리표시자로 쓴다. 보안 경고 박스를 넣는다.

■ 5. 편집/저장 기능(부록 B로 이미 구현됨, 그대로 유지)
- 문구 영역에는 class="ed"를 붙인다. [편집 모드]에서 이 영역이 점선으로 표시되고 직접 수정된다.
- [저장(HTML)]은 편집 상태·토스트를 제거한 깨끗한 HTML을 내려받게 한다. 교체한 이미지도 함께 저장된다.
- 코드 박스의 [복사] 버튼은 data-copy="아이디"와 <pre id="아이디">를 짝으로 맞춘다.

■ 6. 제작 후 자체 검증(모두 통과해야 완료)
1) 내장한 이미지가 원본 파일과 바이트 단위로 같은지 비교
2) JS 문법 검사 통과
3) 상단 메뉴 앵커(#...)가 모두 실제 id와 연결되는지
4) data-copy 값이 모두 실제 <pre id>와 연결되는지
5) HTML 태그가 짝이 맞는지
6) [편집 모드]·[저장(HTML)] 버튼이 각각 1개이고 우측 상단 고정 클래스 안에 있는지
7) 이미지 자리 안내 박스가 남아 있다면 몇 개인지 세어 보고
- 브라우저로 화면을 직접 못 봤다면 "화면은 직접 확인하지 못했고 구조·문법·링크·이미지만 검사했다"고 사실대로 말한다.

■ 7. 최종 답변 형식(짧게)
- 첫 문장: 무엇을 만들었는지(파일 링크)
- 이미지 표: 그림 번호 / 파일명 / 들어간 위치
- 달라진 점·주의할 점(위 캡처 불일치, 미확인 사항)
- 수정 방법 한 줄(편집 모드 → 저장)
- 군더더기 설명·다른 제안은 하지 않는다.

[입력]
(여기에 「1. 입력 양식」을 채워서 붙여 넣기)
````

---

## 3. 문서 구조 규격 (요약표)

| 영역 | 클래스/요소 | 내용 |
|---|---|---|
| 히어로 | `.hero` `.badge` `h1` `.meta` | 제목·부제·작성일·대상·방식 |
| 상단 메뉴 | `.nav` `.nav-in a` | 앵커 링크, 스크롤 시 상단 고정 |
| **우측 상단 도구** | `.topbar` `#btnEdit` `#btnSave` | 화면 오른쪽 위 고정, 인쇄 시 숨김 |
| 파트 제목 | `.part` `.part-h` `.tag` | PART A~D |
| 카드 | `.card` | 목적·표·체크리스트 |
| 요약 3칸 | `.grid3` `.mini` | 한 번만 하는 일 / 자동화 / 범위 |
| 흐름 | `.flow` `.n` `.n.next` `.ar` | 초록=이 문서 단계, 회색=이후 단계 |
| 단계 카드 | `.step` `.step-h` `.num` `.who` | 번호 배지 + 제목 + 담당 라벨 |
| 하위 제목 | `.sub` | "4-1. …" |
| 박스 | `.check` `.warn` `.note` | 확인 포인트 / 주의 / 참고 |
| 이미지 | `figure.shot` `.frame` `figcaption` `.shot-tools` | 원본 이미지 + 캡션 + 교체 버튼 |
| 코드 | `.codebox` `pre` `.btn[data-copy]` | 복사 버튼 포함 |
| FAQ | `.faq details summary` | 아코디언 |
| 편집 대상 | `.ed` | 편집 모드에서 수정 가능한 문구 |

색상 기준: 짙은 청록 `#0f4c5c`(제목·표 머리), 초록 청록 `#0f766e`(포인트), 빨강 `#d92d20`(눌러야 할 것), 주황 `#b45309`(주의).

---

## 4. 컴포넌트 HTML 스니펫 (그대로 복사해서 사용)

**단계 카드**
```html
<div class="step" id="s4">
  <div class="step-h"><div class="num">4</div><h3 class="ed">단계 제목</h3><span class="who">직접 수행</span></div>
  <div class="sub">4-1. 하위 제목</div>
  <figure class="shot" data-slot="step4-1">
    <div class="frame"><img alt="화면 설명(스크린리더용)" src="__IMG41__"></div>
    <div class="shot-tools"><label class="btn">🖼 이미지 교체<input type="file" accept="image/*"></label></div>
    <figcaption class="ed"><b>그림 4-1.</b> <span class="red">눌러야 할 메뉴</span>를 설명</figcaption>
  </figure>
  <ol class="ed">
    <li>첫 번째 행동 <b>화면에 보이는 이름</b></li>
    <li>두 번째 행동</li>
  </ol>
  <div class="check"><b class="t">✔ 확인 포인트</b> <span class="ed">성공 시 화면에 보이는 것</span></div>
  <div class="warn"><b class="t">⚠ 안 보일 때</b> <span class="ed">원인과 대처</span></div>
  <div class="note ed">화면 구성은 개편으로 바뀔 수 있습니다.</div>
</div>
```

**이미지 자리(캡처가 없을 때만)**
```html
<figure class="shot" data-slot="step4-1">
  <div class="frame"><div class="ph"><b>[이미지 자리] 화면 이름</b>원본 캡처를 아래 버튼으로 넣어 주세요.</div></div>
  <div class="shot-tools"><label class="btn">🖼 이미지 넣기/교체<input type="file" accept="image/*"></label></div>
  <figcaption class="ed"><b>그림 4-1.</b> 설명</figcaption>
</figure>
```
※ `.ph` 스타일이 필요하면 CSS에 아래 3줄을 추가합니다.
```css
.ph{padding:38px 20px;text-align:center;color:var(--mute);background:repeating-linear-gradient(45deg,#f8fafb,#f8fafb 10px,#f1f5f7 10px,#f1f5f7 20px)}
.ph b{display:block;color:var(--teal);font-size:15px;margin-bottom:4px}
```

**코드 박스(복사 버튼)**
```html
<div class="codebox"><button type="button" class="btn" data-copy="c1">복사</button><pre id="c1">코드 내용 (&amp; 는 &amp;amp; 로 쓰기)</pre></div>
```

**FAQ**
```html
<details><summary>질문</summary><p class="ed">답변</p></details>
```

---

## 5. 이미지 내장 방법 (원본 그대로)

HTML 안의 이미지 자리에 `__IMG41__`처럼 자리표시자를 두고, 아래 스크립트로 **원본 파일을 변형 없이** base64로 넣습니다.

```python
import base64
U='/mnt/user-data/uploads/'
def b64(name):
    return 'data:image/png;base64,'+base64.b64encode(open(U+name,'rb').read()).decode()
t=open('template.html',encoding='utf-8').read()
for key,name in [('__IMG41__','step4-1.png'),('__IMG42__','step4-2.png')]:   # 필요한 만큼 추가
    t=t.replace(key,b64(name))
assert '__IMG' not in t          # 안 바뀐 자리표시자가 없는지 확인
open('/mnt/user-data/outputs/주제_매뉴얼.html','w',encoding='utf-8').write(t)
```
- JPG이면 `data:image/jpeg;base64,`로 바꿉니다.
- 한 번 만든 파일을 고칠 때는 `template.html`(자리표시자 버전)을 수정해서 다시 생성하는 방식이 가장 안전합니다. 작업 폴더가 초기화될 수 있으니, 템플릿이 없으면 완성 HTML을 열어 같은 위치를 직접 수정합니다.

**검증 스크립트(제작 후 실행)**
```python
import re,base64,subprocess,html.parser
U='/mnt/user-data/uploads/'
t=open('/mnt/user-data/outputs/주제_매뉴얼.html',encoding='utf-8').read()
# 1) 이미지 원본 일치 (HTML 등장 순서대로 파일명을 나열)
srcs=re.findall(r'<img[^>]*src="data:image/\w+;base64,([^"]+)"',t)
for s,name in zip(srcs,['step4-1.png','step4-2.png']):
    print(name, base64.b64decode(s)==open(U+name,'rb').read())
# 2) JS 문법
open('t.js','w').write(re.search(r'<script>(.*)</script>',t,re.S).group(1))
print('js ok' if subprocess.run(['node','--check','t.js']).returncode==0 else 'js error')
# 3) 앵커·복사 버튼 연결
ids=set(re.findall(r'id="([^"]+)"',t))
print('깨진 앵커:',[h for h in re.findall(r'href="#([^"]+)"',t) if h not in ids])
print('깨진 복사:',[c for c in re.findall(r'data-copy="([^"]+)"',t) if c not in ids])
# 4) 태그 짝
class P(html.parser.HTMLParser):
    def __init__(s):super().__init__();s.st=[];s.bad=[]
    def handle_starttag(s,tag,a):
        if tag not in('meta','input','img','br','link'):s.st.append(tag)
    def handle_endtag(s,tag):
        if s.st and s.st[-1]==tag:s.st.pop()
        else:s.bad.append(tag)
p=P();p.feed(t);print('태그 오류:',p.bad,p.st)
# 5) 우측 상단 도구 막대
print('편집버튼',t.count('id="btnEdit"'),'저장버튼',t.count('id="btnSave"'),'topbar' in t)
```

---

## 6. 이번 작업에서 얻은 교훈 (그대로 지침에 반영됨)

| 겪은 일 | 원인 | 지침에 반영한 규칙 |
|---|---|---|
| 캡처 4장 중 1장만 작업 공간에 남음 | 파일명이 모두 `image.png`라 덮어쓰기 | 캡처 파일명을 서로 다르게 `stepN-M.png`로 올린다 |
| 캡처로 그린 이미지가 "원본이 아님" | 화면을 보고 다시 그리면 원본이 아니다 | 원본 바이트 그대로 base64 내장, 비교 검증 |
| 안내한 메뉴 위치가 실제와 달랐음 (⋯ 메뉴 vs = 메뉴) | 화면 구성이 설명과 다름 | 캡처가 설명과 다르면 캡처 기준으로 수정하고 사용자에게 알림 |
| step4-2가 "창"이 아니라 "결과 화면"이었음 | 파일명과 내용이 어긋남 | 캡처 내용에 맞춰 배치하고 배치 사실을 알림 |
| 편집/저장 버튼이 메뉴바 안에 있어 위치가 불안정 | 메뉴바 폭에 종속 | 우측 상단 고정 `.topbar`로 분리 |
| 직접 실행하지 않은 코드 호출을 사실처럼 보일 위험 | 근거 없는 확신 | "참고용 · 직접 실행해 확인한 것이 아님" 표시 |
| 브라우저로 화면을 못 본 채 완료 선언할 위험 | 검증 수단 부족 | 검사한 범위(구조·문법·링크·이미지)만 사실대로 보고 |
| 다운로드 파일명에 `1`, `2`가 붙음 | 같은 이름의 이전 파일과 구분 | 파일명을 새로 지어 겹침을 줄이고, 번호가 붙을 수 있음을 알림 |

---

## 7. 수정 요청용 짧은 프롬프트 모음

- 이미지 교체: `step4-2.png를 그림 4-2 자리에 원본 그대로 교체해 줘. 다른 부분은 건드리지 마.`
- 단계 추가: `STEP 6을 추가해 줘: (제목/행동). 그림은 step6-1.png. 기존 STEP 번호와 앵커 메뉴도 함께 갱신해.`
- 문구만 수정: `STEP 5의 2번 문장을 "…"로 바꿔 줘. 구조·디자인·이미지는 그대로 유지.`
- 도구 막대 위치: `편집 모드/저장 버튼은 항상 화면 오른쪽 위에 고정(.topbar). 메뉴바 안에 넣지 마.`
- 검증만: `완성된 HTML을 부록 검증 스크립트로 점검하고 결과만 표로 알려 줘.`
- 다른 주제에 재사용: `이 지침서로 [주제] 매뉴얼을 만들어 줘. [입력 양식]은 아래와 같아. (양식 붙여넣기)`

---

## 8. 완료 기준 체크리스트

- [ ] HTML 파일 1개, 파일만 열어도 디자인이 적용됨 (외부 의존 없음)
- [ ] 우측 상단에 `✎ 편집 모드` · `💾 저장(HTML)` 고정
- [ ] 모든 캡처가 원본 그대로 들어가 있고 그림 번호가 STEP과 맞음
- [ ] 각 STEP에 확인 포인트(✔)가 있음
- [ ] 미확인 내용은 "참고용"으로 표시됨
- [ ] 민감값은 `{자리표시자}`로만 표기됨
- [ ] 검증 항목 1~7 통과 및 보고
- [ ] 최종 답변이 짧고, 표 1개 + 주의사항 위주

---

## 부록 A. CSS 전체 (그대로 사용)

```css
:root{--teal:#0f4c5c;--teal2:#0f766e;--teal-soft:#e6f4f1;--ink:#1f2933;--mute:#5b6b76;--line:#d9e2e7;--bg:#f3f6f8;--warn:#b45309;--warn-bg:#fff7e6;--red:#d92d20;--ok:#0f766e;--ok-bg:#e8f6f0;--code:#111c26}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Malgun Gothic','Apple SD Gothic Neo','Noto Sans KR',sans-serif;line-height:1.7;font-size:15px}
a{color:var(--teal2)}
.hero{background:linear-gradient(135deg,#0b3945 0%,#0f4c5c 55%,#0f766e 100%);color:#fff;padding:44px 20px 36px}
.hero-in{max-width:960px;margin:0 auto}
.badge{display:inline-block;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3);border-radius:999px;padding:3px 12px;font-size:12px;letter-spacing:.3px}
.hero h1{margin:12px 0 6px;font-size:30px;line-height:1.3}
.hero p{margin:0;color:#d4ecea;font-size:15px}
.hero .meta{margin-top:16px;display:flex;flex-wrap:wrap;gap:8px 18px;font-size:13px;color:#bfe3df}
.nav{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid var(--line);box-shadow:0 2px 6px rgba(15,76,92,.07)}
.nav-in{max-width:960px;margin:0 auto;display:flex;gap:4px;overflow-x:auto;padding:0 12px;align-items:center}
.nav a{white-space:nowrap;text-decoration:none;color:var(--mute);font-size:14px;font-weight:600;padding:14px 12px;border-bottom:3px solid transparent}
.nav a:hover{color:var(--teal);border-bottom-color:var(--teal2)}
.topbar{position:fixed;top:7px;right:14px;z-index:40;display:flex;gap:6px;background:rgba(255,255,255,.96);border:1px solid var(--line);border-radius:10px;padding:5px 6px;box-shadow:0 2px 8px rgba(15,76,92,.18)}
.topbar .btn{white-space:nowrap}
.nav-in{padding-right:250px}
.wrap{max-width:960px;margin:0 auto;padding:28px 16px 60px}
.part{margin-top:36px}
.part-h{display:flex;align-items:center;gap:10px;margin:0 0 14px}
.part-h .tag{background:var(--teal);color:#fff;border-radius:6px;font-size:12px;font-weight:700;padding:3px 10px}
.part-h h2{margin:0;font-size:22px;color:var(--teal)}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:20px 22px;margin-bottom:16px;box-shadow:0 1px 3px rgba(15,76,92,.05)}
.card h3{margin:0 0 8px;font-size:17px;color:var(--teal)}
.lead{font-size:16px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.mini{background:var(--teal-soft);border-radius:10px;padding:14px 16px}
.mini b{display:block;color:var(--teal);margin-bottom:4px}
table{width:100%;border-collapse:collapse;font-size:14px;margin:6px 0}
th,td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
th{background:var(--teal);color:#fff;font-weight:700}
tr:nth-child(even) td{background:#f8fbfc}
.flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:8px 0}
.flow .n{background:var(--teal2);color:#fff;border-radius:8px;padding:6px 12px;font-size:13px;font-weight:700}
.flow .n.next{background:#94a3b8}
.flow .ar{color:var(--mute)}
.step{background:#fff;border:1px solid var(--line);border-left:6px solid var(--teal2);border-radius:12px;padding:20px 22px;margin-bottom:20px;box-shadow:0 1px 3px rgba(15,76,92,.05)}
.step-h{display:flex;gap:12px;align-items:center;margin-bottom:10px}
.num{flex:none;width:38px;height:38px;border-radius:50%;background:var(--teal2);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:17px}
.step-h h3{margin:0;font-size:19px;color:var(--teal)}
.who{font-size:12px;background:var(--teal-soft);color:var(--teal);border-radius:999px;padding:2px 10px;margin-left:auto;white-space:nowrap}
.step ol,.step ul{margin:8px 0 8px 4px;padding-left:22px}
.step li{margin:5px 0}
.sub{margin:16px 0 6px;font-weight:700;color:var(--teal)}
.check,.warn,.note{border-radius:10px;padding:12px 16px;margin:12px 0;font-size:14px}
.check{background:var(--ok-bg);border:1px solid #b7e2d1}
.check b.t{color:var(--ok)}
.warn{background:var(--warn-bg);border:1px solid #f5d9a8}
.warn b.t{color:var(--warn)}
.note{background:#eef3f7;border:1px solid var(--line)}
.red{color:var(--red);font-weight:700}
kbd,code{background:#eef2f5;border:1px solid var(--line);border-radius:5px;padding:1px 6px;font-family:Consolas,'D2Coding',monospace;font-size:13px}
figure.shot{margin:14px 0 18px}
.frame{border:1px solid var(--line);border-radius:10px;background:#fff;overflow:hidden}
.frame img{display:block;width:100%;height:auto}
figcaption{font-size:13px;color:var(--mute);margin-top:6px}
figcaption b{color:var(--teal)}
.shot-tools{margin-top:6px}
.btn{display:inline-block;cursor:pointer;border:1px solid var(--teal2);background:#fff;color:var(--teal2);border-radius:8px;padding:5px 12px;font-size:12.5px;font-weight:700;font-family:inherit}
.btn:hover{background:var(--teal2);color:#fff}
.btn.fill{background:var(--teal2);color:#fff}
.btn.fill:hover{background:var(--teal)}
.btn input{display:none}
.codebox{position:relative;margin:10px 0}
.codebox pre{margin:0;background:var(--code);color:#e5edf3;border-radius:10px;padding:16px;overflow-x:auto;font-family:Consolas,'D2Coding',monospace;font-size:13px;line-height:1.6;white-space:pre}
.codebox .btn{position:absolute;top:8px;right:8px;background:#233444;color:#cfe5e2;border-color:#3b5266;padding:3px 10px;font-size:12px}
.codebox .btn:hover{background:var(--teal2);color:#fff}
.faq details{border:1px solid var(--line);border-radius:10px;background:#fff;margin-bottom:8px;padding:2px 16px}
.faq summary{cursor:pointer;font-weight:700;color:var(--teal);padding:12px 0}
.faq details[open] summary{border-bottom:1px solid var(--line);margin-bottom:8px}
.cl{list-style:none;padding:0;margin:0}
.cl li{padding:8px 4px;border-bottom:1px dashed var(--line)}
.cl input{margin-right:8px;transform:scale(1.2)}
.foot{margin-top:40px;padding:22px 16px;text-align:center;color:var(--mute);font-size:13px;border-top:1px solid var(--line)}
#toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#0b3945;color:#fff;border-radius:8px;padding:9px 18px;font-size:13px;opacity:0;pointer-events:none;transition:opacity .2s;z-index:50}
#toast.on{opacity:1}
body.editing .ed{outline:1px dashed #38bdf8;outline-offset:2px;background:#f0f9ff}
body.editing .ed:focus{outline:2px solid #0284c7}
.editbar{display:none;background:#0284c7;color:#fff;text-align:center;font-size:13px;padding:6px}
body.editing .editbar{display:block}
@media(max-width:720px){.grid3{grid-template-columns:1fr}.hero h1{font-size:23px}.who{display:none}.nav-in{padding-right:12px;padding-top:44px}.nav a{padding:10px 12px}.topbar{right:8px;top:6px}}
@media print{.nav,.topbar,.shot-tools,.codebox .btn,.editbar,#toast{display:none!important}body{background:#fff}.card,.step{box-shadow:none;break-inside:avoid}.hero{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
```

---

## 부록 B. JavaScript 전체 (그대로 사용)

기능: 이미지 교체(원본 그대로), 코드 복사, 편집 모드, 저장(HTML 내려받기), 토스트. `{{문서명}}`만 실제 문서 이름으로 바꿉니다.

```javascript
(function(){
  var toastEl=document.getElementById('toast'),tt;
  function toast(m){toastEl.textContent=m;toastEl.className='on';clearTimeout(tt);tt=setTimeout(function(){toastEl.className='';},1800);}
  function copyText(t){
    if(navigator.clipboard&&window.isSecureContext){return navigator.clipboard.writeText(t);}
    return new Promise(function(res,rej){var a=document.createElement('textarea');a.value=t;a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();try{document.execCommand('copy')?res():rej();}catch(e){rej(e);}document.body.removeChild(a);});
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest('[data-copy]');if(!b)return;
    var el=document.getElementById(b.getAttribute('data-copy'));if(!el)return;
    copyText(el.innerText).then(function(){toast('복사했습니다');},function(){toast('복사 실패: 직접 선택해 복사하세요');});
  });
  function bindShot(fig){
    var inp=fig.querySelector('input[type=file]');if(!inp)return;
    inp.addEventListener('change',function(){
      var f=inp.files&&inp.files[0];if(!f)return;
      var r=new FileReader();
      r.onload=function(){
        var fr=fig.querySelector('.frame');
        fr.innerHTML='';
        var im=document.createElement('img');im.alt=f.name;im.src=r.result;fr.appendChild(im);
        toast('이미지를 교체했습니다 (원본 그대로)');
      };
      r.readAsDataURL(f);
    });
  }
  Array.prototype.forEach.call(document.querySelectorAll('figure.shot'),bindShot);
  var editing=false,btnEdit=document.getElementById('btnEdit');
  btnEdit.addEventListener('click',function(){
    editing=!editing;
    document.body.classList.toggle('editing',editing);
    Array.prototype.forEach.call(document.querySelectorAll('.ed'),function(n){
      if(editing){n.setAttribute('contenteditable','true');}else{n.removeAttribute('contenteditable');}
    });
    btnEdit.textContent=editing?'✔ 편집 끝내기':'✎ 편집 모드';
  });
  document.getElementById('btnSave').addEventListener('click',function(){
    var clone=document.documentElement.cloneNode(true);
    var b=clone.querySelector('body');if(b)b.classList.remove('editing');
    Array.prototype.forEach.call(clone.querySelectorAll('[contenteditable]'),function(n){n.removeAttribute('contenteditable');});
    var t=clone.querySelector('#toast');if(t)t.className='';
    var eb=clone.querySelector('#btnEdit');if(eb)eb.textContent='✎ 편집 모드';
    var html='<!DOCTYPE html>\n'+clone.outerHTML;
    var blob=new Blob([html],{type:'text/html;charset=utf-8'});
    var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='{{문서명}}_수정본.html';
    document.body.appendChild(a);a.click();document.body.removeChild(a);
    setTimeout(function(){URL.revokeObjectURL(a.href);},1000);
    toast('수정본을 내려받았습니다');
  });
})();
```

---

## 부록 C. 문서 뼈대 HTML

`{{ }}`로 표시한 곳만 채웁니다. 단계 카드는 「4. 컴포넌트 HTML 스니펫」을 STEP 수만큼 복제합니다.

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{문서 제목}}</title>
<style>
/* ← 부록 A의 CSS 전체를 여기에 그대로 붙여 넣기 */
</style>
</head>
<body>

<div class="topbar" id="topbar">
  <button type="button" class="btn" id="btnEdit">✎ 편집 모드</button>
  <button type="button" class="btn fill" id="btnSave">💾 저장(HTML)</button>
</div>

<header class="hero"><div class="hero-in">
  <span class="badge">{{배지: 예) API 연동 가이드 · 매뉴얼}}</span>
  <h1 class="ed">{{문서 제목}} <span style="font-weight:400">– {{부제 짧게}}</span></h1>
  <p class="ed">{{한 줄 설명}}</p>
  <div class="meta"><span class="ed">작성일 {{날짜}}</span><span class="ed">대상: {{대상}}</span><span class="ed">방식: {{방식}}</span></div>
</div></header>

<nav class="nav"><div class="nav-in">
  <a href="#a">A. 소개</a>
  <a href="#s1">STEP 1 {{짧은 이름}}</a>
  <!-- STEP 수만큼 반복 -->
  <a href="#c">C. 다음 단계</a>
  <a href="#d">D. FAQ</a>
</div></nav>
<div class="editbar">편집 모드: 점선 박스로 표시된 문구를 클릭해 직접 고친 뒤 [저장(HTML)]을 누르면 수정본이 내려받아집니다.</div>

<main class="wrap">

<section class="part" id="a">
  <div class="part-h"><span class="tag">PART A</span><h2>서비스 소개와 준비물</h2></div>
  <div class="card">
    <h3>이 매뉴얼로 하는 일</h3>
    <p class="lead ed">{{목적 2~3문장}}</p>
    <div class="grid3" style="margin-top:12px">
      <div class="mini"><b>① 한 번만 하는 일</b><span class="ed">{{설명}}</span></div>
      <div class="mini"><b>② 코드로 자동화</b><span class="ed">{{설명}}</span></div>
      <div class="mini"><b>③ 이 문서의 범위</b><span class="ed">{{설명}}</span></div>
    </div>
  </div>
  <div class="card">
    <h3>필요한 항목</h3>
    <table>
      <tr><th style="width:18%">항목</th><th style="width:16%">개수</th><th>용도</th></tr>
      <tr><td><b>{{항목}}</b></td><td>{{개수}}</td><td class="ed">{{용도}}</td></tr>
    </table>
    <div class="warn"><b class="t">⚠ 알아둘 점</b> {{주의}}</div>
  </div>
  <div class="card">
    <h3>전체 흐름</h3>
    <div class="flow">
      <span class="n">1 {{단계명}}</span><span class="ar">▶</span>
      <span class="n">2 {{단계명}}</span><span class="ar">▶</span>
      <span class="n next">{{이 문서 이후 단계}}</span>
    </div>
  </div>
  <div class="card">
    <h3>시작 전 체크</h3>
    <ul class="cl">
      <li><label><input type="checkbox"> {{준비물}}</label></li>
    </ul>
  </div>
</section>

<section class="part" id="b">
  <div class="part-h"><span class="tag">PART B</span><h2>따라 하기 (STEP 1 ~ N)</h2></div>
  <!-- 「4. 컴포넌트 HTML 스니펫」의 단계 카드를 STEP 수만큼 반복 (id="s1", "s2" …) -->
</section>

<section class="part" id="c">
  <div class="part-h"><span class="tag">PART C</span><h2>다음 단계 (참고)</h2></div>
  <div class="note ed">이 파트는 참고용입니다. 직접 실행해 확인한 것이 아니므로 처음 실행할 때 응답과 오류 메시지를 확인하세요.</div>
  <!-- 필요 시 .card 안에 .codebox 사용. 입력에 없으면 PART C 전체 생략 후 메뉴에서도 제거 -->
</section>

<section class="part faq" id="d">
  <div class="part-h"><span class="tag">PART D</span><h2>자주 묻는 질문</h2></div>
  <details><summary>{{질문}}</summary><p class="ed">{{답변}}</p></details>
</section>

<div class="foot ed">{{문서 제목}} · 작성일 {{날짜}}<br>이 문서는 [편집 모드]로 문구를 고치고 [저장(HTML)]으로 수정본을 내려받을 수 있습니다. 이미지는 각 그림 아래 버튼으로 교체합니다.</div>
</main>
<div id="toast"></div>

<script>
/* ← 부록 B의 JS 전체를 여기에 그대로 붙여 넣기 ({{문서명}} 은 실제 이름으로 교체) */
</script>
</body>
</html>
```

---

## 부록 D. 마지막 점검 질문 (제작자가 스스로 확인)

1. 첨부된 캡처 개수와 문서 속 그림 개수가 같은가? 다르면 이유를 알렸는가?
2. 파일명(`stepN-M.png`)과 문서 속 그림 번호(`그림 N-M`)가 어긋나는 곳을 사용자에게 알렸는가?
3. 캡처에서 읽을 수 있는 실제 문구(버튼·메뉴 이름)로 단계를 썼는가?
4. 확인하지 못한 내용을 사실처럼 쓰지 않았는가?
5. 최종 답변이 짧고, 요청하지 않은 제안이 없는가?

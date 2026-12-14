# DDL 기반 대시보드 설계·디자인·퍼블리시 프롬프트 지침서

> 테이블 DDL(텍스트 또는 캡처 이미지)을 분석해 **① 대시보드 기능 정의 → ② 디자인 이미지 → ③ HTML 퍼블리시**까지 단계별로 진행하는 범용 프롬프트입니다.
> 어떤 테이블이 와도 `{{변수}}`만 바꿔 그대로 재사용할 수 있도록 작성했습니다.

---

## 0. 사용 방법

1. 아래 **[공통 변수]**를 채웁니다. 모르는 값은 비워 두면 AI가 DDL을 보고 추정한 뒤 `추정`이라고 표시합니다.
2. **[공통 규칙]**은 모든 단계 프롬프트 맨 앞에 함께 붙여 넣습니다. 같은 대화를 이어서 쓰면 처음 한 번만 붙여도 됩니다.
3. 1단계 → 2단계 → 3단계 순서로 실행합니다. 각 단계 결과를 확인하고, 수정이 필요하면 **[단계별 수정 요청 예시]**를 사용합니다.
4. 한 번에 끝내고 싶으면 **[부록 A. 원샷 통합 프롬프트]**를 사용합니다.

---

## 1. 공통 변수

| 변수 | 설명 | 예시 |
|---|---|---|
| `{{TABLE_NAME}}` | 분석할 테이블명 | `TB_LOGIN_HIST` |
| `{{TABLE_DESC}}` | 테이블의 업무적 의미(한 줄) | 사용자 로그인 이력 |
| `{{DDL_INPUT}}` | DDL 원문 또는 "첨부 이미지 참고" | `CREATE TABLE ...` |
| `{{SERVICE_CONTEXT}}` | 서비스/업무 배경 | 소상공인 콘텐츠 운영 플랫폼 |
| `{{DASHBOARD_USER}}` | 대시보드를 보는 사람 | 운영 관리자 |
| `{{DASHBOARD_GOAL}}` | 대시보드로 판단하려는 것 | 일별 이용 추이와 이상 징후 확인 |
| `{{DB_TYPE}}` | DB 종류 | PostgreSQL / MySQL / Oracle |
| `{{RELATED_TABLES}}` | 조인 가능한 관련 테이블(선택) | `TB_USER(user_id)` |
| `{{DESIGN_SCRIPT_SRC}}` | 디자인용 스크립트 CDN | `https://cdn.tailwindcss.com` |
| `{{CHART_SCRIPT_SRC}}` | 차트 라이브러리 CDN | `https://cdn.jsdelivr.net/npm/apexcharts` |
| `{{THEME}}` | 색상·분위기 | 밝은 톤, 포인트 컬러 #4F46E5 |
| `{{SCREEN_SIZE}}` | 기준 해상도 | 1920×1080 (데스크톱 우선, 반응형) |
| `{{LANGUAGE}}` | 화면 언어 | 한국어 |

---

## 2. 공통 규칙 (모든 단계 앞에 붙이기)

```text
[공통 규칙]
- 답변은 {{LANGUAGE}}로 작성한다.
- 입력된 DDL(텍스트/이미지)에 있는 컬럼명, 타입, 제약조건, 코멘트만 사실로 취급한다.
- DDL에 없는 내용(코드값 의미, 업무 규칙, 데이터 분포 등)을 사용할 때는 반드시 [추정]이라고 표시한다.
- 이미지로 받은 DDL은 먼저 텍스트로 옮겨 적고, 판독이 불확실한 글자는 [판독 불확실]로 표시한다.
- 컬럼명은 DDL 원문 그대로 사용하고 임의로 바꾸지 않는다.
- 각 단계 결과물은 다음 단계의 입력으로 그대로 쓸 수 있도록 지정된 형식을 지킨다.
- 이전 단계에서 확정된 내용(지표명, 차트 구성, 화면 배치)은 사용자가 요청하지 않는 한 바꾸지 않는다.
- 확인이 필요한 사항은 마지막에 "확인 필요 사항"으로 모아서 질문한다. 질문 때문에 작업을 멈추지 말고 합리적인 가정으로 먼저 완성한다.
```

---

## 3. 1단계 — DDL 분석 및 대시보드 기능 정의

### 3-1. 프롬프트

```text
[1단계: 대시보드 기능 정의]

첨부한 DDL(또는 아래 DDL)은 {{TABLE_NAME}} 테이블이야. ({{TABLE_DESC}})
서비스 배경: {{SERVICE_CONTEXT}}
대시보드 사용자: {{DASHBOARD_USER}}
대시보드 목적: {{DASHBOARD_GOAL}}
DB: {{DB_TYPE}}
관련 테이블(있다면): {{RELATED_TABLES}}

DDL:
{{DDL_INPUT}}

이 테이블을 가지고 대시보드를 구성하려고 해.
아래 순서와 형식대로 대시보드 기능을 설계해줘.

1) DDL 정리
   - 컬럼명 / 타입 / NULL 여부 / PK·FK·인덱스 / 코멘트를 표로 정리
   - 이미지로 받은 경우 원문 텍스트 DDL도 함께 출력

2) 컬럼 역할 분류 (표)
   - 식별자(ID), 시간(일시/일자), 범주(코드·상태·유형), 수치(금액·건수·시간),
     텍스트(메모·URL), 사용자/주체, 시스템 컬럼(등록자·수정일 등)으로 분류
   - 각 컬럼이 대시보드에서 쓰이는 용도: 집계 기준 / 필터 / 측정값 / 상세 표시 / 미사용

3) 테이블 성격 판단
   - 이력(로그)형 / 마스터형 / 트랜잭션형 / 스냅샷형 중 무엇인지와 근거
   - 이력형이면: 이벤트 기준 시간 컬럼, 상태 변화 추적 가능 여부, 1건의 의미(grain)

4) 핵심 지표(KPI) 정의 — 4~6개
   | KPI명 | 정의 | 계산식 | 사용 컬럼 | 비교 기준(전일/전주/전월) | 집계 SQL({{DB_TYPE}}) |

5) 차트 구성 — 4~8개
   | 차트ID | 차트 제목 | 목적(어떤 질문에 답하는가) | 차트 유형 | X축 | Y축/값 | 그룹(시리즈) | 사용 컬럼 | 집계 SQL |
   - 차트 유형은 ApexCharts에서 지원하는 유형(line, area, bar, column, donut, pie,
     heatmap, radialBar, treemap, scatter 등)으로만 선택
   - 시간 추이 / 구성 비율 / 순위 / 분포 / 상태 흐름 관점을 골고루 포함

6) 상세 목록(테이블 그리드)
   - 표시 컬럼, 정렬 기준, 페이지당 건수, 행 클릭 시 동작, 상태값 배지 표시 규칙

7) 필터·검색 조건
   | 필터명 | 입력 형태(기간/셀렉트/검색어/토글) | 대상 컬럼 | 기본값 |

8) 화면 레이아웃(와이어프레임)
   - 영역 순서: 헤더 → 필터 → KPI 카드 → 차트 영역 → 상세 목록
   - 12컬럼 그리드 기준으로 각 요소의 위치와 너비를 텍스트 와이어프레임으로 표현

9) 이상 징후·알림 규칙 (해당 시)
   - 예: 실패율 급증, 특정 상태 장기 체류, 데이터 미수집 구간

10) 데이터 품질·성능 고려사항
   - NULL·코드 미정의·중복 가능성, 대용량 시 필요한 인덱스·집계 테이블 제안

11) 확인 필요 사항
   - 코드값 의미, 업무 규칙 등 DDL만으로 알 수 없는 것

마지막에 2단계(디자인)에 넘길 "대시보드 명세 요약"을 아래 형식으로 출력해줘.
[대시보드 명세 요약]
- 대시보드명:
- 사용자/목적:
- 필터: (목록)
- KPI 카드: (KPI명 / 샘플값 / 증감률)
- 차트: (차트ID / 제목 / 유형 / 배치 위치)
- 상세 목록: (컬럼 목록)
- 레이아웃: (와이어프레임)
```

### 3-2. 결과 점검 체크리스트

- [ ] DDL의 모든 컬럼이 역할 분류 표에 빠짐없이 들어갔는가
- [ ] KPI와 차트마다 사용 컬럼과 집계 SQL이 있는가
- [ ] DDL에 없는 코드값 의미 등에 `[추정]` 표시가 있는가
- [ ] 이력 테이블이면 기준 시간 컬럼과 1건의 의미(grain)가 정의되었는가
- [ ] "대시보드 명세 요약"이 출력되었는가

---

## 4. 2단계 — 대시보드 디자인 이미지

### 4-1. 프롬프트

```text
[2단계: 대시보드 디자인 이미지]

1단계의 [대시보드 명세 요약]을 기준으로 대시보드 화면을 디자인해서 이미지로 만들어줘.
설명만 하지 말고 반드시 이미지를 생성해줘.

디자인 조건:
- 해상도/비율: {{SCREEN_SIZE}}, 가로형(landscape)
- 테마: {{THEME}}
- 스타일: 최신 SaaS 관리자 대시보드, 흰색 카드, 둥근 모서리, 옅은 그림자, 넉넉한 여백
- 레이아웃: 1단계 와이어프레임 순서와 배치를 그대로 따른다
  (상단 헤더 → 필터 바 → KPI 카드 한 줄 → 차트 그리드 → 상세 목록 표)
- KPI 카드: 지표명, 큰 숫자, 전기 대비 증감률(상승 초록/하락 빨강), 작은 아이콘
- 차트: 명세에 정의된 차트 유형을 그대로 사용 (임의로 다른 유형으로 바꾸지 않음)
- 상세 목록: 5~8행 샘플, 상태값은 색상 배지
- 화면 텍스트는 {{LANGUAGE}}로, 지표명·차트 제목은 명세와 동일하게 표기
- 숫자는 실제 데이터가 아닌 자연스러운 샘플 값 사용
- 좌측 사이드 메뉴는 넣지 않는다(대시보드 본문만). 필요하면 별도로 요청함

이미지 생성 후 아래 내용도 함께 정리해줘. (3단계 퍼블리시 기준으로 사용)
[디자인 토큰]
- 색상: 배경 / 카드 / 주요 텍스트 / 보조 텍스트 / 포인트 / 성공 / 경고 / 위험 / 차트 팔레트(5~6색)
- 글꼴 크기: 페이지 제목 / 카드 제목 / KPI 숫자 / 본문 / 표
- 간격·모서리: 카드 패딩, 카드 간격, 모서리 반경
- 영역별 그리드 배치(12컬럼 기준)
```

### 4-2. 결과 점검 체크리스트

- [ ] 명세의 KPI·차트·목록이 모두 이미지에 있는가
- [ ] 차트 유형이 명세와 일치하는가
- [ ] 한글 텍스트가 깨지지 않았는가 (깨지면 "텍스트를 최소화하고 레이아웃 중심으로 다시" 요청)
- [ ] 디자인 토큰이 함께 출력되었는가

> 참고: 이미지 생성 모델은 한글·숫자 표기가 부정확할 수 있습니다. 이미지는 **레이아웃·톤 확인용**으로 보고, 정확한 텍스트는 3단계 HTML에서 맞춥니다.

---

## 5. 3단계 — HTML 화면 퍼블리시

### 5-1. 프롬프트

```text
[3단계: HTML 퍼블리시]

1단계 [대시보드 명세 요약]과 2단계 디자인 이미지·[디자인 토큰]을 기준으로
대시보드 본문만 HTML로 퍼블리싱해줘.

[기술 조건]
- 단일 .html 파일 하나로 완성한다. (복사해서 브라우저로 바로 열면 동작)
- 디자인은 <script src="{{DESIGN_SCRIPT_SRC}}"></script> 를 이용한다.
- 차트는 ApexCharts만 사용한다: <script src="{{CHART_SCRIPT_SRC}}"></script>
- 순수 HTML + 순수 JavaScript(Vanilla JS)만 사용한다.
  React/Vue/jQuery, 빌드 도구, 모듈(import/export), 외부 CSS 파일, fetch/AJAX는 사용하지 않는다.
- 사이드 메뉴·로그인·GNB 등 대시보드 외 요소는 넣지 않는다.

[데이터 작성 규칙]
- KPI 카드, 필터 옵션, 상세 목록 표 등 차트가 아닌 데이터는
  JavaScript로 생성하지 말고 HTML에 직접 작성한다. (서버 템플릿 바인딩이 쉽도록)
- 바인딩 대상 요소에는 data-field 속성으로 DDL 컬럼명 또는 KPI명을 표시한다.
  예) <span data-field="kpi_total_count">12,480</span>
      <td data-field="login_dt">2026-12-14 10:21</td>
- 상세 목록 표는 <tbody> 안에 샘플 행 5~10개를 직접 작성하고,
  반복 단위가 되는 첫 번째 <tr>에 주석 <!-- row template --> 을 단다.
- 차트 데이터만 JavaScript 안에 데이터셋 객체로 작성한다.
  · 모든 차트 데이터는 파일 상단의 const CHART_DATA = { ... } 하나에 모은다.
  · 키는 1단계 차트ID를 사용한다. 예) CHART_DATA.dailyTrend = { categories: [...], series: [...] }
  · 차트 옵션(색상·축·툴팁)과 데이터를 분리한다.
    데이터 교체 시 CHART_DATA만 바꾸면 되도록 한다.
  · 각 데이터셋 위에 원천 SQL(1단계 집계 SQL)을 주석으로 단다.

[화면 구성 규칙]
- 영역 순서와 배치는 1단계 와이어프레임 / 2단계 디자인을 그대로 따른다.
- 각 영역은 <section id="..."> 로 구분하고 주석으로 영역명을 표시한다.
- 차트 컨테이너 id는 chart-{차트ID} 형식으로 통일한다.
- 색상·글꼴·간격은 [디자인 토큰]을 따른다. 차트 팔레트도 토큰 색상을 사용한다.
- 숫자는 천 단위 콤마, 증감률은 ▲/▼와 색상으로 표시한다.
- 상태값은 배지(색상 + 텍스트)로 표시한다.
- 반응형: 데스크톱 기준 12컬럼, 태블릿 2열, 모바일 1열로 쌓이게 한다.
- 창 크기 변경 시 차트가 깨지지 않게 한다.

[JavaScript 구조]
- <script>는 </body> 직전에 하나만 둔다. 구성 순서:
  1) const CHART_DATA  — 차트 데이터셋
  2) const THEME       — 차트 공통 색상·글꼴
  3) function build{차트ID}Options(data) — 차트별 옵션 생성 함수
  4) function renderCharts() — 모든 차트 렌더링
  5) document.addEventListener('DOMContentLoaded', renderCharts)
- 나중에 데이터를 교체할 수 있도록 updateChart(chartId, newData) 함수를 제공한다.
- 필터 UI는 화면 표시까지만 구현하고, 동작 연결 위치는 // TODO: 필터 연동 주석으로 남긴다.
- 모든 주요 블록에 한글 주석을 단다.

[출력]
- 완성된 HTML 전체 코드를 생략 없이 출력하고, .html 파일로도 만들어줘.
- 코드 뒤에 아래 [바인딩 매핑표]를 함께 정리해줘.
  | 화면 요소 | 선택자(id / data-field) | 데이터 출처(컬럼/KPI) | 원천 SQL 또는 계산식 |
```

### 5-2. HTML 기본 골격 (AI에게 함께 제시하면 결과가 더 일정해짐)

```html
<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{{대시보드명}}</title>
  <!-- 디자인 -->
  <script src="{{DESIGN_SCRIPT_SRC}}"></script>
  <!-- 차트 -->
  <script src="{{CHART_SCRIPT_SRC}}"></script>
</head>
<body>
  <main id="dashboard">
    <!-- [영역1] 헤더 -->
    <section id="header"></section>

    <!-- [영역2] 필터 -->
    <section id="filters"></section>

    <!-- [영역3] KPI 카드 : 값은 HTML에 직접 작성 -->
    <section id="kpis">
      <div class="kpi-card">
        <p>총 건수</p>
        <strong data-field="kpi_total_count">12,480</strong>
        <span data-field="kpi_total_count_rate">▲ 4.2%</span>
      </div>
    </section>

    <!-- [영역4] 차트 : 컨테이너만 HTML, 데이터는 JS -->
    <section id="charts">
      <div id="chart-dailyTrend"></div>
    </section>

    <!-- [영역5] 상세 목록 : 행 데이터는 HTML에 직접 작성 -->
    <section id="detail-list">
      <table>
        <thead><tr><th>컬럼1</th></tr></thead>
        <tbody>
          <!-- row template -->
          <tr><td data-field="column_1">샘플값</td></tr>
        </tbody>
      </table>
    </section>
  </main>

  <script>
    /* 1) 차트 데이터셋 : 이 객체만 교체하면 차트가 바뀜 */
    const CHART_DATA = {
      /* SQL: SELECT DATE(col_dt) d, COUNT(*) FROM {{TABLE_NAME}} GROUP BY d */
      dailyTrend: { categories: [], series: [] }
    };

    /* 2) 차트 공통 테마 */
    const THEME = { colors: [], fontFamily: 'Pretendard, sans-serif' };

    /* 3) 차트별 옵션 생성 */
    function buildDailyTrendOptions(data) { return {}; }

    /* 4) 렌더링 */
    const charts = {};
    function renderCharts() {
      charts.dailyTrend = new ApexCharts(
        document.querySelector('#chart-dailyTrend'),
        buildDailyTrendOptions(CHART_DATA.dailyTrend)
      );
      charts.dailyTrend.render();
    }

    /* 5) 데이터 교체용 */
    function updateChart(chartId, newData) {
      if (!charts[chartId]) return;
      charts[chartId].updateOptions({ xaxis: { categories: newData.categories } });
      charts[chartId].updateSeries(newData.series);
    }

    document.addEventListener('DOMContentLoaded', renderCharts);
  </script>
</body>
</html>
```

### 5-3. 결과 점검 체크리스트

- [ ] 파일을 브라우저로 열었을 때 콘솔 오류 없이 모든 차트가 보이는가
- [ ] `<script src>`는 디자인·차트 두 개만 쓰고 프레임워크가 없는가
- [ ] KPI·목록 값은 HTML에, 차트 데이터는 `CHART_DATA`에만 있는가
- [ ] `data-field` 값이 DDL 컬럼명·KPI명과 일치하는가
- [ ] 차트 컨테이너 id가 `chart-{차트ID}` 형식인가
- [ ] 모바일 폭에서 1열로 쌓이고 차트가 잘리지 않는가
- [ ] 바인딩 매핑표가 출력되었는가

> `<script src>` CDN(예: Tailwind Play CDN)은 프로토타입·시안 용도로 적합합니다. 운영 배포 시에는 빌드된 CSS 사용 여부를 별도로 판단하세요.

---

## 6. 단계별 수정 요청 예시

| 상황 | 요청 문구 |
|---|---|
| KPI 교체 | `KPI 중 '평균 처리시간'을 빼고 '실패율'로 바꿔줘. 나머지는 그대로 유지해줘.` |
| 차트 유형 변경 | `chart-statusRatio를 donut에서 가로 bar로 바꿔줘. 데이터와 위치는 유지.` |
| 디자인 톤 변경 | `레이아웃은 그대로 두고 다크 테마로 이미지를 다시 만들어줘.` |
| 디자인 → HTML 불일치 | `2단계 이미지와 비교해서 다른 부분을 목록으로 정리하고 HTML을 이미지에 맞춰 수정해줘.` |
| 데이터 형태 변경 | `CHART_DATA를 서버 응답 JSON 구조 {label, value} 배열에 맞게 바꾸고 변환 함수를 추가해줘.` |
| 부분 수정 | `#detail-list 영역만 수정해서 해당 부분 코드만 보여주고, 전체 파일도 갱신해줘.` |

---

## 부록 A. 원샷 통합 프롬프트

```text
[공통 규칙] (위 2장 내용 붙여넣기)

첨부한 DDL은 {{TABLE_NAME}} 테이블이야. ({{TABLE_DESC}})
배경: {{SERVICE_CONTEXT}} / 사용자: {{DASHBOARD_USER}} / 목적: {{DASHBOARD_GOAL}} / DB: {{DB_TYPE}}

아래 3단계를 순서대로 모두 진행해줘. 각 단계 결과는 다음 단계의 기준이 된다.

1단계: 본 지침서 3-1의 1)~11) 형식으로 대시보드 기능을 설계하고 [대시보드 명세 요약]을 출력.
2단계: 명세 요약 기준으로 대시보드 디자인 이미지를 생성하고 [디자인 토큰]을 출력.
3단계: 명세와 디자인 기준으로 대시보드 본문만 단일 HTML 파일로 퍼블리싱.
  - 디자인: <script src="{{DESIGN_SCRIPT_SRC}}"></script>
  - 차트: ApexCharts <script src="{{CHART_SCRIPT_SRC}}"></script>
  - 순수 HTML + Vanilla JS
  - KPI·목록 데이터는 HTML에 직접 작성(data-field 표시), 차트 데이터만 JS의 CHART_DATA에 작성
  - 전체 코드 + .html 파일 + [바인딩 매핑표] 출력
```

---

## 부록 B. 테이블 유형별 추천 차트 가이드

AI가 1단계에서 차트를 고를 때 참고하도록 함께 제시할 수 있습니다.

| 컬럼 조합 | 추천 질문 | 추천 차트(ApexCharts) |
|---|---|---|
| 일시 + 건수 | 시간에 따라 얼마나 발생하나? | line / area / column |
| 일시(요일·시간대) + 건수 | 언제 몰리나? | heatmap |
| 범주(상태·유형) + 건수 | 구성 비율은? | donut / pie |
| 범주 + 건수 (항목 많음) | 상위 N개는? | bar (가로) / treemap |
| 일시 + 범주 + 건수 | 유형별 추이는? | stacked column / multi-line |
| 수치 단일 값 vs 목표 | 목표 대비 달성률은? | radialBar |
| 수치 두 개 | 상관관계가 있나? | scatter |
| 이전상태 → 이후상태(이력) | 상태가 어떻게 바뀌나? | stacked bar / heatmap(전이 행렬) |
| 시작일시 + 종료일시 | 처리 시간 분포는? | column(구간 히스토그램) / boxPlot |

---

## 부록 C. 이력(History) 테이블 분석 시 추가 확인 항목

- 1행의 의미: 이벤트 1건인지, 상태 변경 1건인지, 일 단위 스냅샷인지
- 기준 시간 컬럼: 발생일시 / 등록일시 / 수정일시 중 집계 기준
- 대상 식별자: 어떤 엔터티(사용자·주문·게시물 등)의 이력인지
- 이전값/이후값 컬럼 존재 여부 → 상태 전이 분석 가능 여부
- 삭제·취소 이력 처리 방식(논리 삭제 플래그, 취소 이벤트 행 등)
- 데이터 보관 기간과 파티션·인덱스 유무 → 대시보드 기본 조회 기간 결정

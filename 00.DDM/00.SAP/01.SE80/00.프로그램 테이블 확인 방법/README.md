# SAP SE80 - 프로그램 관련 테이블 확인 방법

> SE80 Object Navigator에서 ABAP 프로그램 및 Include 소스코드를 확인하여 프로그램에서 참조하는 테이블과 구조체를 확인하는 방법

---

## 1. 개요

- **기능명** : SE80 프로그램 관련 테이블 확인
- **목적** : ABAP 프로그램에서 참조하는 테이블 및 구조체 확인
- **사용 T-Code** : SE80
- **대상 객체** : ABAP Program / Include
- **확인 방법** : 프로그램 소스코드 내 TABLES 선언 및 데이터 조회 구문 확인

### 1.1 기능 설명

SAP SE80(Object Navigator)을 이용하여 특정 프로그램을 탐색하고, 프로그램에 연결된 Include 소스코드를 확인하여 관련 테이블 및 구조체를 파악할 수 있습니다.

프로그램 소스코드 내 `TABLES` 선언을 통해 참조 객체를 확인할 수 있으며, 실제 데이터 조회 여부 및 사용 용도는 `SELECT`, `INSERT`, `UPDATE`, `DELETE` 등의 소스코드를 추가로 확인해야 합니다.

---

## 2. 접속 방법

### 2.1 SAP T-Code

| 항목 | 내용 |
|---|---|
| T-Code | SE80 |
| 기능 | Object Navigator |
| 조회 대상 | Package / Program / Include |

1. SAP GUI에 접속합니다.
2. 명령 입력창에 `SE80`을 입력합니다.
3. Enter를 눌러 Object Navigator를 실행합니다.

---

## 3. Package 조회

### 3.1 Package 선택

SE80 실행 후 Repository Browser에서 Browser Selection을 `Package`로 선택합니다.

| 항목 | 입력값 |
|---|---|
| Browser Selection | Package |
| Package | ZMAPP |

Package 입력 후 조회하여 해당 Package에 포함된 개발 객체를 탐색합니다.

![SE80 Package 조회](./img_01.png)

---

## 4. 프로그램 탐색

### 4.1 프로그램 조회

Repository Browser에서 조회한 Package 내 `프로그램` 항목을 펼쳐 대상 프로그램을 탐색합니다.

| 항목 | 내용 |
|---|---|
| Package | ZMAPP |
| 프로그램 | YPPMAC00010 |
| 객체 유형 | ABAP Program |

1. Package `ZMAPP`을 조회합니다.
2. Repository Browser의 프로그램 항목을 펼칩니다.
3. 대상 프로그램 `YPPMAC00010`을 선택합니다.
4. 프로그램 하위에 포함된 Dictionary 구조 및 Include 객체를 확인합니다.

### 4.2 프로그램 하위 객체 확인

프로그램을 펼치면 프로그램에 포함된 관련 개발 객체를 탐색할 수 있습니다.

예시:

| 객체 | 설명 |
|---|---|
| YPPMAC00010 | 메인 프로그램 |
| Dictionary 구조 | 프로그램에서 참조하는 Dictionary 객체 |
| MARC | SAP 표준 Dictionary 객체 |
| SSCRFIELDS | 선택 화면 관련 구조 |
| ZMDMAT1000 | 사용자 정의 Dictionary 객체 |

---

## 5. Include 소스코드 확인

### 5.1 Include 조회

프로그램 하위 Include 또는 관련 소스코드를 선택하여 ABAP Editor에서 내용을 확인합니다.

예시 Include:

`YPPMAC00010T01`

Include 소스코드에는 프로그램에서 사용하는 테이블 선언, 데이터 정의, 상수 및 공통 로직 등이 포함될 수 있습니다.

![Include 소스코드](./images/se80_include_table.png)

### 5.2 TABLES 선언 확인

소스코드에서 `TABLES` 구문을 확인합니다.

```abap
TABLES: SSCRFIELDS, MARC, ZMDMAT1000.
```

위 선언을 통해 다음 객체가 참조되고 있음을 확인할 수 있습니다.

| 선언 객체 | 설명 |
|---|---|
| SSCRFIELDS | 선택 화면 관련 구조 |
| MARC | 자재별 플랜트 데이터 관련 SAP 표준 테이블 |
| ZMDMAT1000 | 사용자 정의 Dictionary 객체 |

<sub>※ TABLES 선언은 해당 객체를 프로그램에서 참조하는 선언입니다. 실제 데이터 조회 여부는 SELECT 등 데이터 처리 구문을 확인해야 합니다.</sub>

---

## 6. 관련 테이블 및 구조체 확인 절차

### 6.1 확인 절차

1. SE80 실행
2. Repository Browser에서 Package 선택
3. 대상 Package 입력 및 조회
4. 프로그램 목록에서 대상 프로그램 선택
5. 프로그램 및 Include 객체 탐색
6. Include 소스코드 열기
7. `TABLES` 선언 확인
8. `SELECT`, `INSERT`, `UPDATE`, `DELETE` 구문 확인
9. 실제 데이터 처리 대상 테이블 확인

### 6.2 소스코드 주요 확인 구문

| 구문 | 확인 목적 |
|---|---|
| TABLES | 테이블 및 Dictionary 객체 선언 확인 |
| SELECT | 데이터 조회 대상 확인 |
| INSERT | 데이터 신규 등록 대상 확인 |
| UPDATE | 데이터 수정 대상 확인 |
| DELETE | 데이터 삭제 대상 확인 |
| FROM | 데이터 조회 및 처리 대상 확인 |
| JOIN | 여러 테이블 간 관계 확인 |

---

## 7. 확인 대상 객체 정리

| 프로그램 | Include | 객체명 | 유형 | 확인 내용 |
|---|---|---|---|---|
| YPPMAC00010 | YPPMAC00010T01 | SSCRFIELDS | Structure | 선택 화면 관련 구조 |
| YPPMAC00010 | YPPMAC00010T01 | MARC | Table | 플랜트별 자재 데이터 |
| YPPMAC00010 | YPPMAC00010T01 | ZMDMAT1000 | 사용자 정의 객체 | Dictionary 객체 |

<sub>※ 위 목록은 화면의 TABLES 선언 기준으로 확인한 객체입니다. 실제 조회 및 수정에 사용되는 테이블은 프로그램 전체 소스코드를 추가로 확인해야 합니다.</sub>

---

## 8. 유의사항

- `TABLES` 선언만으로 실제 DB 조회 여부를 판단할 수 없습니다.
- 프로그램 내 여러 Include에 데이터 처리 로직이 분리되어 있을 수 있습니다.
- 실제 테이블 사용 여부를 확인하려면 SELECT 및 데이터 처리 구문을 확인해야 합니다.
- Dictionary 객체가 테이블인지 구조체인지 확인하려면 SE11에서 객체 정의를 확인할 수 있습니다.
- SAP 표준 테이블과 사용자 정의 테이블을 구분하여 정리하는 것이 좋습니다.

---

## 9. 변경 이력

| 날짜 | 버전 | 변경 내용 | 작성자 |
|---|---|---|---|
| YYYY-MM-DD | 1.0.0 | 최초 작성 | |
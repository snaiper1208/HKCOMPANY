# SAP SE80 - Object Navigator

> SAP ABAP 개발 객체를 탐색하고 생성, 조회, 수정 및 관리하는 ABAP Workbench 도구

---

## 1. 개요

- **기능명** : SE80 (Object Navigator)
- **기능 목적** : SAP ABAP 개발 객체의 통합 관리 및 개발 작업 수행
- **주요 기능** : 프로그램, 클래스, 함수 그룹, DDIC 객체 등의 탐색 및 개발
- **접속 T-Code** : `SE80`
- **개발 환경** : SAP GUI / ABAP Workbench
- **최초 작성일** : YYYY-MM-DD
- **최종 수정일** : YYYY-MM-DD

### 1.1 기능 설명

SE80은 SAP ABAP 개발 환경에서 다양한 개발 객체를 통합적으로 탐색하고 관리할 수 있는 도구입니다.

Object Navigator를 통해 패키지 및 개발 객체를 조회하고, 각 객체의 소스코드 또는 정의 내용을 확인하거나 편집할 수 있습니다.

### 1.2 주요 활용 목적

- ABAP 프로그램 개발 및 수정
- 클래스 및 인터페이스 관리
- 함수 모듈 및 함수 그룹 관리
- 데이터 사전 객체 조회 및 관리
- 패키별 개발 객체 관리
- 개발 객체 활성화 및 오류 확인

---

## 2. 접속 방법

### 2.1 SAP T-Code

| 항목 | 내용 |
|---|---|
| T-Code | SE80 |
| 메뉴 | SAP GUI Command Field |
| 실행 방법 | 명령 입력창에 SE80 입력 후 Enter |

### 2.2 접속 화면

![SE80 초기 화면](./images/se80_main.png)

<sub>※ 실제 SAP SE80 화면 캡처 이미지를 images/se80_main.png 경로에 등록합니다.</sub>

---

## 3. 화면 구성

### 3.1 초기 화면 구성

SE80 실행 시 개발 객체 탐색을 위한 Object Navigator 화면이 표시됩니다.

| 화면 영역 | 설명 |
|---|---|
| Menu Bar | 개발 및 객체 관리 관련 메뉴 |
| Toolbar | 주요 기능 실행을 위한 툴바 |
| Object Navigator | 개발 객체 탐색 및 선택 |
| Browser Selection | 탐색할 객체 유형 선택 |
| Browser Entry | 객체 또는 검색 대상 입력 |
| Browser Tree | 패키지 및 개발 객체 트리 조회 |
| Work Area | 선택한 객체의 조회 및 편집 영역 |

![SE80 화면 구성](./images/se80_layout.png)

### 3.2 Object Navigator

Object Navigator는 SAP 개발 객체를 탐색하고 관리하는 주요 영역입니다.

객체 유형을 선택하고 검색 조건 또는 객체명을 입력하여 개발 객체를 조회할 수 있습니다.

![Object Navigator](./images/se80_object_navigator.png)

---

## 4. 주요 기능

### 4.1 ABAP 프로그램 관리

ABAP 프로그램을 조회하고 소스코드를 작성 및 수정할 수 있습니다.

| 기능 | 설명 |
|---|---|
| 프로그램 조회 | 기존 ABAP 프로그램 검색 및 조회 |
| 프로그램 생성 | 신규 ABAP 프로그램 생성 |
| 소스코드 편집 | ABAP 소스코드 작성 및 수정 |
| 프로그램 활성화 | 개발 객체 활성화 |
| 오류 확인 | 문법 오류 및 활성화 오류 확인 |

![ABAP 프로그램](./images/se80_program.png)

### 4.2 Class / Interface 관리

ABAP Object 기반 개발 객체인 클래스 및 인터페이스를 관리할 수 있습니다.

| 기능 | 설명 |
|---|---|
| Class 조회 | 기존 클래스 조회 |
| Class 생성 | 신규 클래스 생성 |
| Interface 조회 | 인터페이스 정의 확인 |
| Method 관리 | 메서드 정의 및 구현 |
| 활성화 | 클래스 및 인터페이스 활성화 |

![Class Builder](./images/se80_class.png)

### 4.3 Function Group / Function Module 관리

Function Group 및 Function Module 개발 객체를 조회하고 관리할 수 있습니다.

| 기능 | 설명 |
|---|---|
| Function Group 조회 | 함수 그룹 검색 및 조회 |
| Function Module 조회 | 함수 모듈 검색 및 확인 |
| Function Module 생성 | 신규 함수 모듈 생성 |
| 함수 구현 | 함수 모듈 로직 작성 및 수정 |
| 활성화 | 함수 그룹 및 함수 모듈 활성화 |

![Function Builder](./images/se80_function.png)

### 4.4 Data Dictionary 관리

SAP 데이터 사전 관련 객체를 탐색하고 관리할 수 있습니다.

| 객체 | 설명 |
|---|---|
| Table | 데이터베이스 테이블 |
| Structure | 구조체 정의 |
| Data Element | 데이터 요소 정의 |
| Domain | 도메인 및 데이터 타입 정의 |
| View | 데이터 조회를 위한 View 정의 |

![Data Dictionary](./images/se80_ddic.png)

### 4.5 Package 관리

개발 객체를 패키지 단위로 구성하고 탐색할 수 있습니다.

| 기능 | 설명 |
|---|---|
| Package 조회 | 패키지 정보 및 구성 객체 확인 |
| 객체 탐색 | 패키지에 포함된 개발 객체 조회 |
| 객체 관리 | 패키지 내 개발 객체 관리 |

![Package](./images/se80_package.png)

---

## 5. 주요 개발 객체

| 객체 유형 | 설명 | 관련 T-Code |
|---|---|---|
| Program | ABAP 프로그램 | SE38 |
| Class | ABAP 클래스 | SE24 |
| Interface | ABAP 인터페이스 | SE24 |
| Function Module | 함수 모듈 | SE37 |
| Function Group | 함수 그룹 | SE37 |
| Database Table | 데이터베이스 테이블 | SE11 |
| Structure | 구조체 | SE11 |
| Data Element | 데이터 요소 | SE11 |
| Domain | 도메인 | SE11 |
| Package | 개발 패키지 | SE80 |

---

## 6. 개발 작업 절차

### 6.1 개발 객체 조회

1. SAP GUI 접속
2. T-Code `SE80` 입력
3. Object Navigator 실행
4. Browser Selection에서 조회 대상 선택
5. 객체명 입력 또는 탐색 트리에서 객체 선택
6. 객체 조회

### 6.2 개발 객체 수정

1. SE80에서 수정 대상 객체 조회
2. 객체 선택 및 편집 화면 진입
3. 소스코드 또는 정의 내용 수정
4. 저장
5. 활성화
6. 오류 여부 확인

### 6.3 개발 객체 생성

1. SE80 실행
2. 생성 대상 객체 유형 선택
3. 객체명 입력
4. 생성 기능 실행
5. 객체 속성 및 소스코드 작성
6. 저장
7. 활성화

<sub>※ 객체 유형 및 시스템 설정에 따라 생성 절차가 다를 수 있습니다.</sub>

---

## 7. 관련 T-Code

| T-Code | 명칭 | 설명 |
|---|---|---|
| SE80 | Object Navigator | 개발 객체 통합 탐색 및 관리 |
| SE38 | ABAP Editor | ABAP 프로그램 관리 |
| SE24 | Class Builder | 클래스 및 인터페이스 관리 |
| SE37 | Function Builder | 함수 모듈 관리 |
| SE11 | ABAP Dictionary | 데이터 사전 객체 관리 |
| SE16N | General Table Display | 테이블 데이터 조회 |
| SE10 | Transport Organizer | 전송 요청 관리 |

---

## 8. 유의사항

- 개발 객체 수정 시 기존 로직 및 영향 범위를 확인해야 합니다.
- 객체 수정 후 활성화 여부를 확인해야 합니다.
- 개발 객체의 저장 및 활성화 과정에서 Transport Request가 요구될 수 있습니다.
- 시스템별 권한 및 개발 환경 설정에 따라 접근 가능한 기능이 다를 수 있습니다.
- 운영 시스템에서 개발 객체 수정 시 별도의 개발 및 변경 관리 절차를 준수해야 합니다.

---

## 9. 관련 이미지

| 이미지 | 설명 |
|---|---|
| `./images/se80_main.png` | SE80 초기 화면 |
| `./images/se80_layout.png` | SE80 화면 구성 |
| `./images/se80_object_navigator.png` | Object Navigator |
| `./images/se80_program.png` | 프로그램 관리 화면 |
| `./images/se80_class.png` | Class Builder 화면 |
| `./images/se80_function.png` | Function Builder 화면 |
| `./images/se80_ddic.png` | Data Dictionary 화면 |
| `./images/se80_package.png` | Package 탐색 화면 |

---

## 10. 변경 이력

| 날짜 | 버전 | 변경 내용 | 작성자 |
|---|---|---|---|
| YYYY-MM-DD | 1.0.0 | 최초 작성 | |
| YYYY-MM-DD | 1.0.1 | 내용 수정 | |
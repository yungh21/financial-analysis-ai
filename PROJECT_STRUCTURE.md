# 프로젝트 구조

```
vibe_data/
│
├── 📄 opendart_client.py          # OpenDart API 클라이언트 (핵심)
│   ├── OpenDartClient 클래스
│   ├── get_financial_statement()  # 재무제표 조회
│   ├── parse_financial_data()     # 데이터 파싱
│   ├── get_key_metrics()          # 주요 지표 추출
│   └── calculate_financial_ratios() # 재무 비율 계산
│
├── 📄 gemini_analyzer.py          # Gemini AI 분석기 (핵심)
│   ├── GeminiFinancialAnalyzer 클래스
│   ├── analyze_financial_data()   # 재무 데이터 분석
│   ├── compare_periods()          # 기간별 비교
│   ├── generate_summary()         # 요약 생성
│   └── answer_question()          # Q&A
│
├── 📄 main.py                     # 메인 실행 스크립트
│   ├── 대화형 메뉴 시스템
│   ├── 예제 실행
│   ├── 사용자 정의 분석
│   └── 대화형 Q&A
│
├── 📄 config.py                   # 설정 파일
│   ├── API 키 관리
│   ├── 보고서 코드
│   └── 주요 기업 코드
│
├── 📄 example_simple.py           # 간단한 예제
│   └── 기본 기능 데모
│
├── 📄 example_comparison.py       # 비교 분석 예제
│   └── 기간별 비교 분석
│
├── 📄 requirements.txt            # 패키지 의존성
│   ├── requests
│   └── google-generativeai
│
├── 📄 README.md                   # 프로젝트 개요
│   ├── 주요 기능 소개
│   ├── 설치 방법
│   └── 기본 사용법
│
├── 📄 USAGE_GUIDE.md              # 상세 사용 가이드
│   ├── 시작하기
│   ├── 기본 사용법
│   ├── 고급 기능
│   ├── API 참조
│   └── 문제 해결
│
├── 📄 QUICKSTART.md               # 빠른 시작 가이드
│   └── 5분 안에 시작하기
│
├── 📄 PROJECT_STRUCTURE.md        # 프로젝트 구조 (현재 파일)
│
├── 📄 .gitignore                  # Git 무시 파일
│   ├── Python 캐시
│   ├── 가상환경
│   └── 환경 변수 파일
│
└── 📁 기존 웹 파일들
    ├── index.html
    ├── coffeechat.html
    ├── css/
    ├── js/
    └── assets/
```

## 파일 설명

### 핵심 모듈

#### opendart_client.py
OpenDart API와의 통신을 담당하는 클라이언트 모듈입니다.

**주요 기능:**
- 재무제표 데이터 조회
- JSON 응답 파싱 및 구조화
- 주요 재무 지표 추출
- 재무 비율 자동 계산 (유동비율, 부채비율, ROE, ROA 등)

**사용 예:**
```python
client = OpenDartClient(api_key)
response = client.get_financial_statement("00126380", "2018", "11011")
```

#### gemini_analyzer.py
Google Gemini AI를 활용한 재무 분석 모듈입니다.

**주요 기능:**
- AI 기반 재무 건전성 평가
- 수익성 분석 및 해석
- 기간별 비교 분석
- 자연어 질의응답

**사용 예:**
```python
analyzer = GeminiFinancialAnalyzer(api_key)
analysis = analyzer.analyze_financial_data(company_name, year, report_type, metrics, ratios)
```

### 실행 스크립트

#### main.py
사용자 친화적인 대화형 인터페이스를 제공하는 메인 프로그램입니다.

**기능:**
1. 예제 실행 (삼성전자 2018년)
2. 사용자 정의 분석
3. 대화형 Q&A
4. 결과 저장

#### example_simple.py
가장 기본적인 사용 예제입니다. 빠르게 시스템을 테스트할 수 있습니다.

#### example_comparison.py
두 연도의 재무제표를 비교 분석하는 예제입니다.

### 설정 및 문서

#### config.py
API 키, 보고서 코드, 주요 기업 코드 등을 관리합니다.

#### requirements.txt
필요한 Python 패키지 목록입니다.

#### README.md
프로젝트의 전체 개요와 기본 사용법을 제공합니다.

#### USAGE_GUIDE.md
상세한 사용 방법, API 참조, 문제 해결 가이드를 제공합니다.

#### QUICKSTART.md
5분 안에 시작할 수 있는 빠른 시작 가이드입니다.

## 데이터 흐름

```
1. 사용자 입력
   ↓
2. OpenDartClient.get_financial_statement()
   ↓ (API 호출)
3. OpenDart API 서버
   ↓ (JSON 응답)
4. OpenDartClient.parse_financial_data()
   ↓ (데이터 구조화)
5. OpenDartClient.get_key_metrics()
   OpenDartClient.calculate_financial_ratios()
   ↓ (지표 추출 및 계산)
6. GeminiFinancialAnalyzer.analyze_financial_data()
   ↓ (AI 분석)
7. Gemini API 서버
   ↓ (분석 결과)
8. 사용자에게 출력
```

## 확장 가능성

### 추가 가능한 기능

1. **데이터베이스 연동**
   - SQLite/PostgreSQL에 재무 데이터 저장
   - 히스토리 관리 및 추적

2. **웹 대시보드**
   - Flask/Django로 웹 인터페이스 구축
   - 차트 및 그래프 시각화

3. **자동화**
   - 정기적인 데이터 수집 스케줄러
   - 이메일 리포트 자동 발송

4. **고급 분석**
   - 산업별 벤치마킹
   - 예측 모델링
   - 리스크 분석

5. **엑셀 연동**
   - openpyxl을 사용한 엑셀 리포트 생성
   - 템플릿 기반 자동 보고서

## 의존성 그래프

```
main.py
├── opendart_client.py
│   └── requests
└── gemini_analyzer.py
    └── google-generativeai

example_simple.py
├── opendart_client.py
└── gemini_analyzer.py

example_comparison.py
├── opendart_client.py
└── gemini_analyzer.py

config.py
└── (독립적)
```

## 개발 가이드

### 새로운 기능 추가하기

1. **새로운 재무 비율 추가**
   - `opendart_client.py`의 `calculate_financial_ratios()` 메서드 수정
   - 계산 로직 추가
   - 테스트 코드 작성

2. **새로운 분석 기능 추가**
   - `gemini_analyzer.py`에 새 메서드 추가
   - 프롬프트 설계
   - 예제 코드 작성

3. **새로운 예제 추가**
   - `example_*.py` 형식으로 새 파일 생성
   - README.md에 예제 추가

### 코드 스타일

- **PEP 8** 준수
- **타입 힌트** 사용 권장
- **Docstring** 작성 (Google 스타일)
- **의미 있는 변수명** 사용

### 테스트

```python
# 단위 테스트 예제
import unittest
from opendart_client import OpenDartClient

class TestOpenDartClient(unittest.TestCase):
    def setUp(self):
        self.client = OpenDartClient("test_api_key")
    
    def test_format_amount(self):
        result = self.client.format_amount("1,000,000")
        self.assertEqual(result, 1000000.0)

if __name__ == '__main__':
    unittest.main()
```

## 버전 관리

### 현재 버전: 1.0.0

**주요 기능:**
- OpenDart API 연동
- Gemini AI 분석
- 대화형 인터페이스
- 기간별 비교 분석

### 향후 계획

- **v1.1.0**: 데이터베이스 연동
- **v1.2.0**: 웹 대시보드
- **v2.0.0**: 고급 분석 기능

## 라이선스

교육 및 연구 목적으로 자유롭게 사용 가능합니다.

## 기여 방법

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

**프로젝트 구조에 대한 질문이 있으시면 이슈를 등록해주세요!**


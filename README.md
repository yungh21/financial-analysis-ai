# OpenDart & Gemini 재무제표 분석 시스템

OpenDart API와 Google Gemini AI를 활용하여 기업의 재무제표를 조회하고 AI 기반 분석을 제공하는 시스템입니다.

## 🚀 주요 기능

### 1. OpenDart API 연동
- **단일회사 주요계정 조회**: 기업의 재무제표 데이터를 OpenDart API를 통해 조회
- **다양한 보고서 지원**: 사업보고서, 분기보고서, 반기보고서 등
- **재무 데이터 파싱**: API 응답을 구조화된 형태로 변환

### 2. 최신 Gemini 2.5 AI 분석 ⭐⭐⭐
- **Gemini 2.5 Flash 모델 사용**: Google의 최신 AI 기술 적용 (2024년 12월)
- **최고 수준의 한국어 지원**: 가장 자연스럽고 정확한 분석
- **초고속 응답 속도**: 2.0 대비 2배 빠른 처리 속도

### 2. 재무 분석
- **주요 지표 추출**: 자산총계, 부채총계, 자본총계, 매출액, 영업이익, 당기순이익 등
- **재무 비율 계산**:
  - 유동비율 (유동자산 / 유동부채)
  - 부채비율 (총부채 / 총자본)
  - 영업이익률 (영업이익 / 매출액)
  - 순이익률 (당기순이익 / 매출액)
  - ROE (자기자본이익률)
  - ROA (총자산이익률)

### 3. Gemini 2.5 AI 분석
- **재무 건전성 평가**: 최신 AI 기반 재무 상태 분석
- **수익성 분석**: 영업이익률, ROE, ROA 등 수익성 지표 해석
- **종합 의견**: 투자자 관점에서의 전문적인 분석
- **대화형 Q&A**: 재무 데이터에 대한 자유로운 질의응답
- **다양한 모델 지원**: Gemini 2.5 Flash, 2.0 Flash, 1.5 Flash, 1.5 Pro 선택 가능

## 📋 요구사항

- Python 3.7 이상
- OpenDart API 키
- Google Gemini API 키 (Gemini 2.5 Flash 지원)

## 🔧 설치 방법

1. 저장소 클론 또는 파일 다운로드

2. 필요한 패키지 설치:
```bash
pip install -r requirements.txt
```

3. API 키 설정:
   - `main.py` 파일에서 API 키를 본인의 키로 변경
   ```python
   OPENDART_API_KEY = "your_opendart_api_key"
   GEMINI_API_KEY = "your_gemini_api_key"
   ```

## 📖 사용 방법

### 방법 1: 웹 인터페이스 (권장) 🌐

```bash
# Flask 설치
pip install flask

# 웹 서버 실행
python web_app.py

# 브라우저에서 접속
# http://localhost:5000
```

**특징:**
- ✨ 직관적인 웹 UI
- 📊 실시간 결과 표시
- 💬 대화형 Q&A
- 📱 모바일 지원

자세한 내용은 [WEB_SERVER_GUIDE.md](WEB_SERVER_GUIDE.md)를 참조하세요.

### 방법 2: 커맨드라인 인터페이스

```bash
python main.py
```

### 메뉴 옵션

1. **삼성전자 2018년 사업보고서 분석 (예제)**
   - 미리 설정된 예제로 시스템 기능 체험

2. **사용자 정의 분석**
   - 원하는 기업의 재무제표 분석
   - 필요한 정보:
     - 고유번호 (8자리)
     - 사업연도 (4자리)
     - 보고서 코드

3. **대화형 Q&A**
   - 분석된 재무 데이터에 대해 자유롭게 질문

### 보고서 코드

- `11013`: 1분기보고서
- `11012`: 반기보고서
- `11014`: 3분기보고서
- `11011`: 사업보고서

## 💡 사용 예제

### 예제 1: 프로그래밍 방식 사용

```python
from opendart_client import OpenDartClient
from gemini_analyzer import GeminiFinancialAnalyzer

# 클라이언트 초기화 (Gemini 2.5 Flash 사용)
dart_client = OpenDartClient("your_api_key")
gemini_analyzer = GeminiFinancialAnalyzer("your_gemini_key", model_name='gemini-2.5-flash')

# 재무제표 조회
response = dart_client.get_financial_statement(
    corp_code="00126380",  # 삼성전자
    bsns_year="2018",
    reprt_code="11011"  # 사업보고서
)

# 데이터 파싱
parsed_data = dart_client.parse_financial_data(response)

# 주요 지표 추출
key_metrics = dart_client.get_key_metrics(parsed_data, fs_type='CFS')

# 재무 비율 계산
financial_ratios = dart_client.calculate_financial_ratios(parsed_data, fs_type='CFS')

# AI 분석
analysis = gemini_analyzer.analyze_financial_data(
    company_name="삼성전자",
    year="2018",
    report_type="사업보고서",
    key_metrics=key_metrics,
    financial_ratios=financial_ratios
)

print(analysis)
```

### 예제 2: 대화형 분석

```python
# 분석 결과를 얻은 후
from main import interactive_qa

interactive_qa(parsed_data, company_name="삼성전자")
```

## 📊 출력 예시

### 재무 비율 분석
```
📈 재무 비율 분석
================================================================================

유동비율: 252.91%
부채비율: 36.97%
영업이익률: 24.15%
순이익률: 18.19%
ROE: 17.90%
ROA: 13.07%
```

### AI 분석 결과
```
🤖 Gemini AI 재무 분석
================================================================================

1. 재무 건전성 평가
- 유동비율 252.91%로 매우 우수한 단기 지급능력
- 부채비율 36.97%로 안정적인 재무구조
...
```

## 🏗️ 프로젝트 구조

```
.
├── opendart_client.py      # OpenDart API 클라이언트
├── gemini_analyzer.py      # Gemini AI 분석기
├── main.py                 # 메인 실행 스크립트
├── requirements.txt        # 패키지 의존성
└── README.md              # 프로젝트 문서
```

## 📚 주요 클래스 및 메서드

### OpenDartClient

- `get_financial_statement()`: 재무제표 조회
- `parse_financial_data()`: 데이터 파싱 및 구조화
- `get_key_metrics()`: 주요 지표 추출
- `calculate_financial_ratios()`: 재무 비율 계산

### GeminiFinancialAnalyzer

- `analyze_financial_data()`: 재무 데이터 종합 분석
- `compare_periods()`: 기간별 비교 분석
- `generate_summary()`: 재무제표 요약
- `answer_question()`: 질의응답

## ⚠️ 주의사항

1. **API 키 보안**: API 키를 공개 저장소에 커밋하지 마세요
2. **API 사용 제한**: OpenDart API는 일일 20,000건 요청 제한이 있습니다
3. **데이터 범위**: 2015년 이후 데이터만 제공됩니다
4. **네트워크 연결**: API 호출을 위해 인터넷 연결이 필요합니다

## 🔗 참고 자료

- [OpenDart API 개발가이드](https://opendart.fss.or.kr/guide/main.do)
- [Google Gemini API 문서](https://ai.google.dev/)
- [Gemini 모델 가이드](GEMINI_MODELS.md) - 다양한 Gemini 모델 사용법

## 📝 라이선스

이 프로젝트는 교육 및 연구 목적으로 자유롭게 사용할 수 있습니다.

## 🤝 기여

버그 리포트, 기능 제안, 풀 리퀘스트를 환영합니다!

## 📧 문의

프로젝트 관련 문의사항이 있으시면 이슈를 등록해주세요.


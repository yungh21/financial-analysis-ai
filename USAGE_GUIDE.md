# 사용 가이드

OpenDart & Gemini 재무제표 분석 시스템의 상세 사용 가이드입니다.

## 목차

1. [시작하기](#시작하기)
2. [기본 사용법](#기본-사용법)
3. [고급 기능](#고급-기능)
4. [API 참조](#api-참조)
5. [문제 해결](#문제-해결)

---

## 시작하기

### 1. 환경 설정

#### Python 설치 확인
```bash
python --version
# Python 3.7 이상이어야 합니다
```

#### 패키지 설치
```bash
pip install -r requirements.txt
```

#### API 키 설정

**방법 1: 환경 변수 사용 (권장)**
```bash
# Windows
set OPENDART_API_KEY=your_key_here
set GEMINI_API_KEY=your_key_here

# Linux/Mac
export OPENDART_API_KEY=your_key_here
export GEMINI_API_KEY=your_key_here
```

**방법 2: config.py 파일 수정**
```python
OPENDART_API_KEY = 'your_key_here'
GEMINI_API_KEY = 'your_key_here'
```

### 2. OpenDart API 키 발급

1. [OpenDart 홈페이지](https://opendart.fss.or.kr/) 접속
2. 회원가입 및 로그인
3. 인증키 신청/관리 메뉴에서 API 키 발급
4. 발급받은 40자리 키를 복사

### 3. Gemini API 키 발급

1. [Google AI Studio](https://makersuite.google.com/app/apikey) 접속
2. Google 계정으로 로그인
3. "Create API Key" 버튼 클릭
4. 발급받은 키를 복사

---

## 기본 사용법

### 예제 1: 간단한 조회

```python
from opendart_client import OpenDartClient

# 클라이언트 초기화
client = OpenDartClient("your_api_key")

# 삼성전자 2018년 사업보고서 조회
response = client.get_financial_statement(
    corp_code="00126380",
    bsns_year="2018",
    reprt_code="11011"
)

print(response)
```

### 예제 2: 재무 비율 계산

```python
from opendart_client import OpenDartClient

client = OpenDartClient("your_api_key")

# 데이터 조회 및 파싱
response = client.get_financial_statement("00126380", "2018", "11011")
parsed_data = client.parse_financial_data(response)

# 재무 비율 계산
ratios = client.calculate_financial_ratios(parsed_data, fs_type='CFS')

for ratio_name, value in ratios.items():
    print(f"{ratio_name}: {value}%")
```

### 예제 3: AI 분석

```python
from opendart_client import OpenDartClient
from gemini_analyzer import GeminiFinancialAnalyzer

# 클라이언트 초기화
dart_client = OpenDartClient("opendart_key")
gemini_analyzer = GeminiFinancialAnalyzer("gemini_key")

# 데이터 조회
response = dart_client.get_financial_statement("00126380", "2018", "11011")
parsed_data = dart_client.parse_financial_data(response)
key_metrics = dart_client.get_key_metrics(parsed_data)
financial_ratios = dart_client.calculate_financial_ratios(parsed_data)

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

---

## 고급 기능

### 1. 기간별 비교 분석

```python
from example_comparison import compare_years

# 2017년과 2018년 비교
compare_years(
    corp_code="00126380",
    company_name="삼성전자",
    year1="2017",
    year2="2018"
)
```

### 2. 대화형 Q&A

```python
from main import interactive_qa

# 먼저 재무 데이터를 조회한 후
interactive_qa(parsed_data, company_name="삼성전자")
```

질문 예시:
- "이 회사의 재무 건전성은 어떤가요?"
- "영업이익률이 업계 평균과 비교해서 어떤가요?"
- "부채비율이 높은 이유는 무엇인가요?"
- "투자 관점에서 이 회사를 어떻게 평가하나요?"

### 3. 여러 기업 비교

```python
from opendart_client import OpenDartClient

client = OpenDartClient("your_api_key")

companies = {
    '삼성전자': '00126380',
    'SK하이닉스': '00164779',
    'LG전자': '00401731'
}

results = {}
for name, code in companies.items():
    response = client.get_financial_statement(code, "2018", "11011")
    parsed = client.parse_financial_data(response)
    ratios = client.calculate_financial_ratios(parsed)
    results[name] = ratios

# 비교 출력
for company, ratios in results.items():
    print(f"\n{company}:")
    for ratio_name, value in ratios.items():
        print(f"  {ratio_name}: {value}%")
```

### 4. 결과 저장

```python
import json

# JSON 파일로 저장
with open('financial_report.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_data, f, ensure_ascii=False, indent=2)

# CSV로 저장 (pandas 사용)
import pandas as pd

# 재무상태표를 DataFrame으로 변환
bs_data = parsed_data['CFS']['BS']
df = pd.DataFrame.from_dict(bs_data, orient='index')
df.to_csv('balance_sheet.csv', encoding='utf-8-sig')
```

---

## API 참조

### OpenDartClient

#### `__init__(api_key: str)`
클라이언트를 초기화합니다.

**Parameters:**
- `api_key`: OpenDart API 인증키 (40자리)

#### `get_financial_statement(corp_code: str, bsns_year: str, reprt_code: str) -> Dict`
단일회사 주요계정을 조회합니다.

**Parameters:**
- `corp_code`: 고유번호 (8자리)
- `bsns_year`: 사업연도 (4자리, 2015년 이후)
- `reprt_code`: 보고서 코드
  - `11013`: 1분기보고서
  - `11012`: 반기보고서
  - `11014`: 3분기보고서
  - `11011`: 사업보고서

**Returns:**
- API 응답 딕셔너리

**Raises:**
- `Exception`: API 요청 실패 또는 오류 응답

#### `parse_financial_data(api_response: Dict) -> Dict[str, Dict]`
재무제표 데이터를 구조화합니다.

**Parameters:**
- `api_response`: `get_financial_statement()`의 반환값

**Returns:**
```python
{
    'CFS': {  # 연결재무제표
        'BS': {...},  # 재무상태표
        'IS': {...}   # 손익계산서
    },
    'OFS': {  # 재무제표
        'BS': {...},
        'IS': {...}
    }
}
```

#### `get_key_metrics(parsed_data: Dict, fs_type: str = 'CFS') -> Dict`
주요 재무 지표를 추출합니다.

**Parameters:**
- `parsed_data`: `parse_financial_data()`의 반환값
- `fs_type`: `'CFS'`(연결) 또는 `'OFS'`(개별)

**Returns:**
- 주요 지표 딕셔너리 (총자산, 총부채, 총자본, 매출액, 영업이익, 당기순이익)

#### `calculate_financial_ratios(parsed_data: Dict, fs_type: str = 'CFS') -> Dict`
재무 비율을 계산합니다.

**Parameters:**
- `parsed_data`: `parse_financial_data()`의 반환값
- `fs_type`: `'CFS'`(연결) 또는 `'OFS'`(개별)

**Returns:**
- 재무 비율 딕셔너리 (유동비율, 부채비율, 영업이익률, 순이익률, ROE, ROA)

### GeminiFinancialAnalyzer

#### `__init__(api_key: str)`
분석기를 초기화합니다.

**Parameters:**
- `api_key`: Gemini API 키

#### `analyze_financial_data(company_name: str, year: str, report_type: str, key_metrics: Dict, financial_ratios: Dict) -> str`
재무 데이터를 종합 분석합니다.

**Parameters:**
- `company_name`: 회사명
- `year`: 사업연도
- `report_type`: 보고서 유형
- `key_metrics`: 주요 재무 지표
- `financial_ratios`: 재무 비율

**Returns:**
- 분석 결과 텍스트

#### `compare_periods(company_name: str, current_data: Dict, previous_data: Dict) -> str`
기간별 재무 데이터를 비교 분석합니다.

**Parameters:**
- `company_name`: 회사명
- `current_data`: 당기 데이터
- `previous_data`: 전기 데이터

**Returns:**
- 비교 분석 결과 텍스트

#### `generate_summary(company_name: str, parsed_data: Dict, fs_type: str = 'CFS') -> str`
재무제표 전체를 요약합니다.

**Parameters:**
- `company_name`: 회사명
- `parsed_data`: 파싱된 재무 데이터
- `fs_type`: `'CFS'` 또는 `'OFS'`

**Returns:**
- 요약 텍스트

#### `answer_question(question: str, financial_data: Dict, context: str = "") -> str`
재무 데이터 기반으로 질문에 답변합니다.

**Parameters:**
- `question`: 사용자 질문
- `financial_data`: 재무 데이터
- `context`: 추가 컨텍스트 (선택사항)

**Returns:**
- 답변 텍스트

---

## 문제 해결

### 자주 발생하는 오류

#### 1. "등록되지 않은 키입니다" (status: 010)
**원인:** API 키가 잘못되었거나 등록되지 않음  
**해결:** API 키를 다시 확인하고 정확히 입력

#### 2. "조회된 데이타가 없습니다" (status: 013)
**원인:** 해당 기업/연도/보고서에 데이터가 없음  
**해결:** 
- 고유번호가 정확한지 확인
- 2015년 이후 연도인지 확인
- 해당 보고서가 제출되었는지 확인

#### 3. "요청 제한을 초과하였습니다" (status: 020)
**원인:** 일일 20,000건 요청 제한 초과  
**해결:** 다음 날까지 대기하거나 요청 수를 줄임

#### 4. API 연결 오류
**원인:** 네트워크 연결 문제  
**해결:**
- 인터넷 연결 확인
- 방화벽 설정 확인
- 프록시 설정 확인

#### 5. Gemini API 오류
**원인:** API 키 문제 또는 할당량 초과  
**해결:**
- API 키 확인
- [Google AI Studio](https://makersuite.google.com/)에서 사용량 확인
- 무료 할당량 초과 시 유료 플랜 고려

### 디버깅 팁

#### 1. 상세 로그 출력
```python
import logging

logging.basicConfig(level=logging.DEBUG)
```

#### 2. API 응답 확인
```python
response = client.get_financial_statement(...)
print(json.dumps(response, ensure_ascii=False, indent=2))
```

#### 3. 단계별 확인
```python
# 1단계: API 호출
response = client.get_financial_statement(...)
print(f"Status: {response.get('status')}")
print(f"Message: {response.get('message')}")

# 2단계: 데이터 파싱
parsed = client.parse_financial_data(response)
print(f"CFS BS keys: {list(parsed['CFS']['BS'].keys())}")

# 3단계: 지표 계산
metrics = client.get_key_metrics(parsed)
print(f"Metrics: {list(metrics.keys())}")
```

### 성능 최적화

#### 1. 캐싱 사용
```python
import functools

@functools.lru_cache(maxsize=100)
def get_cached_data(corp_code, year, report_code):
    client = OpenDartClient(API_KEY)
    return client.get_financial_statement(corp_code, year, report_code)
```

#### 2. 배치 처리
```python
# 여러 기업을 한 번에 처리
companies = ['00126380', '00164779', '00401731']
results = []

for corp_code in companies:
    try:
        response = client.get_financial_statement(corp_code, "2018", "11011")
        results.append(response)
    except Exception as e:
        print(f"Error for {corp_code}: {e}")
        continue
```

---

## 추가 리소스

### 유용한 링크

- [OpenDart API 개발가이드](https://opendart.fss.or.kr/guide/main.do)
- [OpenDart 고유번호 검색](https://opendart.fss.or.kr/api/corpCode.xml)
- [Google Gemini API 문서](https://ai.google.dev/)
- [Python requests 문서](https://requests.readthedocs.io/)

### 기업 고유번호 찾기

```python
# OpenDart에서 전체 기업 고유번호 다운로드
import requests
import zipfile
import io
import xml.etree.ElementTree as ET

url = "https://opendart.fss.or.kr/api/corpCode.xml"
params = {'crtfc_key': 'your_api_key'}

response = requests.get(url, params=params)
with zipfile.ZipFile(io.BytesIO(response.content)) as z:
    with z.open('CORPCODE.xml') as f:
        tree = ET.parse(f)
        root = tree.getroot()
        
        # 특정 기업 찾기
        for corp in root.findall('list'):
            corp_name = corp.find('corp_name').text
            corp_code = corp.find('corp_code').text
            if '삼성' in corp_name:
                print(f"{corp_name}: {corp_code}")
```

---

## 문의 및 지원

문제가 해결되지 않으면:
1. GitHub Issues에 문제 등록
2. 상세한 오류 메시지와 코드 포함
3. Python 버전 및 운영체제 정보 제공

**Happy Analyzing! 📊**


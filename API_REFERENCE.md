# API 레퍼런스

OpenDart & Gemini 재무제표 분석 시스템의 전체 API 문서입니다.

## 목차

- [OpenDartClient](#opendartclient)
- [GeminiFinancialAnalyzer](#geminifinancialanalyzer)
- [데이터 구조](#데이터-구조)
- [상수 및 코드](#상수-및-코드)

---

## OpenDartClient

OpenDart API와 통신하고 재무 데이터를 처리하는 클라이언트입니다.

### 클래스 초기화

```python
OpenDartClient(api_key: str)
```

**Parameters:**
- `api_key` (str): OpenDart API 인증키 (40자리)

**Example:**
```python
from opendart_client import OpenDartClient

client = OpenDartClient("ce1fd4de47dc67bc8060cb6d42b97fb79663aed1")
```

---

### get_financial_statement

```python
get_financial_statement(
    corp_code: str,
    bsns_year: str,
    reprt_code: str
) -> Dict
```

단일회사 주요계정을 조회합니다.

**Parameters:**
- `corp_code` (str): 고유번호 (8자리)
- `bsns_year` (str): 사업연도 (4자리, 2015년 이후)
- `reprt_code` (str): 보고서 코드
  - `'11013'`: 1분기보고서
  - `'11012'`: 반기보고서
  - `'11014'`: 3분기보고서
  - `'11011'`: 사업보고서

**Returns:**
- `Dict`: API 응답 딕셔너리
  ```python
  {
      'status': '000',
      'message': '정상',
      'list': [
          {
              'rcept_no': '...',
              'corp_code': '...',
              'stock_code': '...',
              'account_nm': '...',
              'thstrm_amount': '...',
              # ... 기타 필드
          }
      ]
  }
  ```

**Raises:**
- `Exception`: API 요청 실패 또는 오류 응답

**Example:**
```python
response = client.get_financial_statement(
    corp_code="00126380",  # 삼성전자
    bsns_year="2018",
    reprt_code="11011"
)
print(f"Status: {response['status']}")
print(f"Total items: {len(response['list'])}")
```

---

### parse_financial_data

```python
parse_financial_data(api_response: Dict) -> Dict[str, Dict]
```

API 응답을 구조화된 재무 데이터로 변환합니다.

**Parameters:**
- `api_response` (Dict): `get_financial_statement()`의 반환값

**Returns:**
- `Dict[str, Dict]`: 구조화된 재무 데이터
  ```python
  {
      'CFS': {  # 연결재무제표
          'BS': {  # 재무상태표
              '유동자산': {
                  'rcept_no': '...',
                  'stock_code': '...',
                  'thstrm_amount': '...',
                  'frmtrm_amount': '...',
                  # ...
              },
              '비유동자산': {...},
              # ...
          },
          'IS': {  # 손익계산서
              '매출액': {...},
              '영업이익': {...},
              # ...
          }
      },
      'OFS': {  # 재무제표 (개별)
          'BS': {...},
          'IS': {...}
      }
  }
  ```

**Example:**
```python
parsed_data = client.parse_financial_data(response)

# 연결재무제표의 재무상태표 접근
cfs_bs = parsed_data['CFS']['BS']
print(f"유동자산: {cfs_bs['유동자산']['thstrm_amount']}")
```

---

### get_key_metrics

```python
get_key_metrics(
    parsed_data: Dict,
    fs_type: str = 'CFS'
) -> Dict
```

주요 재무 지표를 추출합니다.

**Parameters:**
- `parsed_data` (Dict): `parse_financial_data()`의 반환값
- `fs_type` (str, optional): 재무제표 유형. 기본값은 `'CFS'`
  - `'CFS'`: 연결재무제표
  - `'OFS'`: 재무제표 (개별)

**Returns:**
- `Dict`: 주요 지표 딕셔너리
  ```python
  {
      '총자산': {
          'thstrm_amount': '339,357,244,000,000',
          'currency': 'KRW',
          # ...
      },
      '총부채': {...},
      '총자본': {...},
      '유동자산': {...},
      '유동부채': {...},
      '매출액': {...},
      '영업이익': {...},
      '당기순이익': {...}
  }
  ```

**Example:**
```python
key_metrics = client.get_key_metrics(parsed_data, fs_type='CFS')

for metric_name, data in key_metrics.items():
    print(f"{metric_name}: {data['thstrm_amount']} {data['currency']}")
```

---

### calculate_financial_ratios

```python
calculate_financial_ratios(
    parsed_data: Dict,
    fs_type: str = 'CFS'
) -> Dict
```

재무 비율을 계산합니다.

**Parameters:**
- `parsed_data` (Dict): `parse_financial_data()`의 반환값
- `fs_type` (str, optional): 재무제표 유형. 기본값은 `'CFS'`

**Returns:**
- `Dict`: 재무 비율 딕셔너리 (단위: %)
  ```python
  {
      '유동비율': 252.91,      # (유동자산 / 유동부채) * 100
      '부채비율': 36.97,       # (총부채 / 총자본) * 100
      '영업이익률': 24.15,     # (영업이익 / 매출액) * 100
      '순이익률': 18.19,       # (당기순이익 / 매출액) * 100
      'ROE': 17.90,           # (당기순이익 / 총자본) * 100
      'ROA': 13.07            # (당기순이익 / 총자산) * 100
  }
  ```

**Example:**
```python
ratios = client.calculate_financial_ratios(parsed_data)

for ratio_name, value in ratios.items():
    print(f"{ratio_name}: {value}%")
```

---

### get_report_type_name

```python
get_report_type_name(reprt_code: str) -> str
```

보고서 코드를 한글 이름으로 변환합니다.

**Parameters:**
- `reprt_code` (str): 보고서 코드

**Returns:**
- `str`: 보고서 이름

**Example:**
```python
name = client.get_report_type_name('11011')
print(name)  # "사업보고서"
```

---

### format_amount

```python
format_amount(amount_str: str) -> Optional[float]
```

금액 문자열을 숫자로 변환합니다.

**Parameters:**
- `amount_str` (str): 쉼표가 포함된 금액 문자열

**Returns:**
- `Optional[float]`: 변환된 숫자 또는 None

**Example:**
```python
amount = client.format_amount("1,000,000")
print(amount)  # 1000000.0
```

---

## GeminiFinancialAnalyzer

Google Gemini AI를 활용한 재무 분석기입니다.

### 클래스 초기화

```python
GeminiFinancialAnalyzer(api_key: str)
```

**Parameters:**
- `api_key` (str): Google Gemini API 키

**Example:**
```python
from gemini_analyzer import GeminiFinancialAnalyzer

analyzer = GeminiFinancialAnalyzer("AIzaSyCzEaYEDNFoU_TJamkwvbmwKva1v67SeIY")
```

---

### analyze_financial_data

```python
analyze_financial_data(
    company_name: str,
    year: str,
    report_type: str,
    key_metrics: Dict,
    financial_ratios: Dict
) -> str
```

재무 데이터를 종합 분석합니다.

**Parameters:**
- `company_name` (str): 회사명
- `year` (str): 사업연도
- `report_type` (str): 보고서 유형 (예: "사업보고서")
- `key_metrics` (Dict): `OpenDartClient.get_key_metrics()`의 반환값
- `financial_ratios` (Dict): `OpenDartClient.calculate_financial_ratios()`의 반환값

**Returns:**
- `str`: AI가 생성한 분석 결과 텍스트

**분석 내용:**
1. 재무 건전성 평가
2. 수익성 분석
3. 전년 대비 변화 추이
4. 강점과 약점
5. 투자자 관점의 종합 의견

**Example:**
```python
analysis = analyzer.analyze_financial_data(
    company_name="삼성전자",
    year="2018",
    report_type="사업보고서",
    key_metrics=key_metrics,
    financial_ratios=financial_ratios
)

print(analysis)
```

---

### compare_periods

```python
compare_periods(
    company_name: str,
    current_data: Dict,
    previous_data: Dict
) -> str
```

기간별 재무 데이터를 비교 분석합니다.

**Parameters:**
- `company_name` (str): 회사명
- `current_data` (Dict): 당기 데이터
  ```python
  {
      'key_metrics': {...},
      'financial_ratios': {...}
  }
  ```
- `previous_data` (Dict): 전기 데이터 (동일 구조)

**Returns:**
- `str`: 비교 분석 결과 텍스트

**분석 내용:**
1. 주요 계정의 증감 분석
2. 성장률 계산 및 평가
3. 재무 구조 변화
4. 수익성 변화
5. 종합 평가 및 향후 전망

**Example:**
```python
comparison = analyzer.compare_periods(
    company_name="삼성전자",
    current_data={'key_metrics': metrics_2018, 'financial_ratios': ratios_2018},
    previous_data={'key_metrics': metrics_2017, 'financial_ratios': ratios_2017}
)

print(comparison)
```

---

### generate_summary

```python
generate_summary(
    company_name: str,
    parsed_data: Dict,
    fs_type: str = 'CFS'
) -> str
```

재무제표 전체를 요약합니다.

**Parameters:**
- `company_name` (str): 회사명
- `parsed_data` (Dict): `OpenDartClient.parse_financial_data()`의 반환값
- `fs_type` (str, optional): 재무제표 유형. 기본값은 `'CFS'`

**Returns:**
- `str`: 요약 텍스트

**요약 내용:**
1. 재무상태표 주요 항목
2. 손익계산서 주요 항목
3. 핵심 포인트 3가지
4. 한 문장 요약

**Example:**
```python
summary = analyzer.generate_summary(
    company_name="삼성전자",
    parsed_data=parsed_data,
    fs_type='CFS'
)

print(summary)
```

---

### answer_question

```python
answer_question(
    question: str,
    financial_data: Dict,
    context: str = ""
) -> str
```

재무 데이터를 기반으로 질문에 답변합니다.

**Parameters:**
- `question` (str): 사용자 질문
- `financial_data` (Dict): 재무 데이터 (parsed_data 또는 key_metrics 등)
- `context` (str, optional): 추가 컨텍스트 정보

**Returns:**
- `str`: AI가 생성한 답변

**Example:**
```python
answer = analyzer.answer_question(
    question="이 회사의 재무 건전성은 어떤가요?",
    financial_data=parsed_data,
    context="회사명: 삼성전자, 연도: 2018"
)

print(answer)
```

---

## 데이터 구조

### API 응답 구조

OpenDart API의 원본 응답 구조:

```python
{
    'status': '000',              # 상태 코드
    'message': '정상',            # 메시지
    'list': [                     # 데이터 리스트
        {
            'rcept_no': '20190401004781',           # 접수번호
            'reprt_code': '11011',                  # 보고서 코드
            'bsns_year': '2018',                    # 사업연도
            'corp_code': '00126380',                # 고유번호
            'stock_code': '005930',                 # 종목코드
            'fs_div': 'CFS',                        # 재무제표구분
            'fs_nm': '연결재무제표',                # 재무제표명
            'sj_div': 'BS',                         # 재무제표구분
            'sj_nm': '재무상태표',                  # 재무제표명
            'account_nm': '유동자산',               # 계정명
            'thstrm_nm': '제 50 기',                # 당기명
            'thstrm_dt': '2018.12.31 현재',        # 당기일자
            'thstrm_amount': '174,697,424,000,000', # 당기금액
            'frmtrm_nm': '제 49 기',                # 전기명
            'frmtrm_dt': '2017.12.31 현재',        # 전기일자
            'frmtrm_amount': '146,982,464,000,000', # 전기금액
            'bfefrmtrm_nm': '제 48 기',             # 전전기명
            'bfefrmtrm_dt': '2016.12.31 현재',     # 전전기일자
            'bfefrmtrm_amount': '141,429,704,000,000', # 전전기금액
            'ord': '1',                             # 정렬순서
            'currency': 'KRW'                       # 통화단위
        },
        # ... 더 많은 항목
    ]
}
```

### 파싱된 데이터 구조

`parse_financial_data()`의 결과:

```python
{
    'CFS': {  # 연결재무제표
        'BS': {  # 재무상태표 (Balance Sheet)
            '유동자산': {
                'rcept_no': '...',
                'stock_code': '...',
                'fs_nm': '연결재무제표',
                'sj_nm': '재무상태표',
                'thstrm_nm': '제 50 기',
                'thstrm_dt': '2018.12.31 현재',
                'thstrm_amount': '174,697,424,000,000',
                'frmtrm_nm': '제 49 기',
                'frmtrm_dt': '2017.12.31 현재',
                'frmtrm_amount': '146,982,464,000,000',
                'bfefrmtrm_nm': '제 48 기',
                'bfefrmtrm_dt': '2016.12.31 현재',
                'bfefrmtrm_amount': '141,429,704,000,000',
                'currency': 'KRW',
                'ord': '1'
            },
            '비유동자산': {...},
            '자산총계': {...},
            '유동부채': {...},
            '비유동부채': {...},
            '부채총계': {...},
            '자본금': {...},
            '이익잉여금': {...},
            '자본총계': {...}
        },
        'IS': {  # 손익계산서 (Income Statement)
            '매출액': {...},
            '영업이익': {...},
            '법인세차감전 순이익': {...},
            '당기순이익(손실)': {...}
        }
    },
    'OFS': {  # 재무제표 (개별)
        'BS': {...},
        'IS': {...}
    }
}
```

---

## 상수 및 코드

### 보고서 코드

```python
REPORT_CODES = {
    '11013': '1분기보고서',
    '11012': '반기보고서',
    '11014': '3분기보고서',
    '11011': '사업보고서'
}
```

### 재무제표 구분

```python
FS_DIV = {
    'CFS': '연결재무제표',
    'OFS': '재무제표'
}
```

### 재무제표 유형

```python
SJ_DIV = {
    'BS': '재무상태표',
    'IS': '손익계산서'
}
```

### 상태 코드

```python
STATUS_CODES = {
    '000': '정상',
    '010': '등록되지 않은 키입니다',
    '011': '사용할 수 없는 키입니다',
    '012': '접근할 수 없는 IP입니다',
    '013': '조회된 데이타가 없습니다',
    '014': '파일이 존재하지 않습니다',
    '020': '요청 제한을 초과하였습니다',
    '021': '조회 가능한 회사 개수가 초과하였습니다',
    '100': '필드의 부적절한 값입니다',
    '101': '부적절한 접근입니다',
    '800': '시스템 점검으로 인한 서비스가 중지 중입니다',
    '900': '정의되지 않은 오류가 발생하였습니다',
    '901': '사용자 계정의 개인정보 보유기간이 만료되었습니다'
}
```

### 주요 기업 고유번호

```python
COMPANY_CODES = {
    '삼성전자': '00126380',
    'SK하이닉스': '00164779',
    'LG전자': '00401731',
    '현대자동차': '00164742',
    'NAVER': '00181485',
    '카카오': '00240871'
}
```

---

## 에러 처리

### Exception 처리 예제

```python
from opendart_client import OpenDartClient

client = OpenDartClient(api_key)

try:
    response = client.get_financial_statement("00126380", "2018", "11011")
    parsed_data = client.parse_financial_data(response)
    
except Exception as e:
    if "status: 010" in str(e):
        print("API 키가 잘못되었습니다.")
    elif "status: 013" in str(e):
        print("데이터가 없습니다.")
    elif "status: 020" in str(e):
        print("요청 제한을 초과했습니다.")
    else:
        print(f"오류 발생: {e}")
```

---

## 사용 예제

### 완전한 워크플로우

```python
from opendart_client import OpenDartClient
from gemini_analyzer import GeminiFinancialAnalyzer

# 1. 초기화
dart_client = OpenDartClient("opendart_api_key")
gemini_analyzer = GeminiFinancialAnalyzer("gemini_api_key")

# 2. 데이터 조회
response = dart_client.get_financial_statement(
    corp_code="00126380",
    bsns_year="2018",
    reprt_code="11011"
)

# 3. 데이터 파싱
parsed_data = dart_client.parse_financial_data(response)

# 4. 지표 추출
key_metrics = dart_client.get_key_metrics(parsed_data, fs_type='CFS')
financial_ratios = dart_client.calculate_financial_ratios(parsed_data, fs_type='CFS')

# 5. AI 분석
analysis = gemini_analyzer.analyze_financial_data(
    company_name="삼성전자",
    year="2018",
    report_type="사업보고서",
    key_metrics=key_metrics,
    financial_ratios=financial_ratios
)

# 6. 결과 출력
print("=== 주요 지표 ===")
for name, data in key_metrics.items():
    print(f"{name}: {data['thstrm_amount']}")

print("\n=== 재무 비율 ===")
for name, value in financial_ratios.items():
    print(f"{name}: {value}%")

print("\n=== AI 분석 ===")
print(analysis)
```

---

**더 많은 정보는 [USAGE_GUIDE.md](USAGE_GUIDE.md)를 참조하세요.**


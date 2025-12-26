# 🌐 웹 서버 사용 가이드

OpenDart & Gemini 재무제표 분석 시스템의 웹 인터페이스 사용 가이드입니다.

---

## 🚀 빠른 시작

### 1단계: Flask 설치

```bash
pip install flask
```

또는 전체 패키지 재설치:

```bash
pip install -r requirements.txt
```

### 2단계: 웹 서버 실행

```bash
python web_app.py
```

### 3단계: 브라우저 접속

웹 브라우저에서 다음 주소로 접속:

```
http://localhost:5000
```

---

## 📊 주요 기능

### 1. 기업 재무 분석
- 주요 기업 선택 (삼성전자, SK하이닉스, LG전자 등)
- 사업연도 입력 (2015년 이후)
- 보고서 유형 선택 (사업보고서, 분기보고서 등)
- 원클릭 분석

### 2. 실시간 AI 분석
- Gemini 2.5 Flash 기반 분석
- 주요 재무 지표 자동 추출
- 재무 비율 자동 계산
- 전문적인 AI 분석 리포트

### 3. 대화형 Q&A
- 분석 결과에 대한 질문
- 실시간 AI 답변
- 자연어 질의응답

---

## 💡 사용 예시

### 예시 1: 삼성전자 분석

1. **기업 선택**: 삼성전자
2. **사업연도**: 2018
3. **보고서 유형**: 사업보고서
4. **분석 시작** 버튼 클릭

→ 약 10-20초 후 분석 결과 표시

### 예시 2: AI 질문하기

분석 결과가 나온 후:

**질문 예시:**
- "이 회사의 재무 건전성은 어떤가요?"
- "부채비율이 높은 이유는 무엇인가요?"
- "투자 관점에서 어떻게 평가하나요?"
- "영업이익률이 업계 평균과 비교해서 어떤가요?"

---

## 🎨 화면 구성

### 메인 화면
```
┌─────────────────────────────────────┐
│  📊 재무제표 AI 분석 시스템          │
│  OpenDart + Gemini 2.5 Flash        │
├─────────────────────────────────────┤
│  🔍 기업 재무 분석                   │
│                                     │
│  기업 선택: [삼성전자 ▼]            │
│  사업연도: [2018]                   │
│  보고서 유형: [사업보고서 ▼]        │
│                                     │
│  [🚀 분석 시작]                     │
└─────────────────────────────────────┘
```

### 결과 화면
```
┌─────────────────────────────────────┐
│  📊 주요 재무 지표                   │
│  ┌─────┐ ┌─────┐ ┌─────┐           │
│  │총자산│ │총부채│ │총자본│           │
│  └─────┘ └─────┘ └─────┘           │
├─────────────────────────────────────┤
│  📈 재무 비율                        │
│  유동비율: 252.91%                  │
│  부채비율: 36.97%                   │
│  ROE: 17.90%                        │
├─────────────────────────────────────┤
│  🤖 Gemini 2.5 AI 분석              │
│  [상세 분석 내용]                   │
├─────────────────────────────────────┤
│  💬 AI에게 질문하기                 │
│  [질문 입력창]  [질문하기]          │
└─────────────────────────────────────┘
```

---

## ⚙️ 설정

### API 키 변경

`web_app.py` 파일을 열고 다음 부분을 수정:

```python
# API 키 설정
OPENDART_API_KEY = "your_opendart_api_key"
GEMINI_API_KEY = "your_gemini_api_key"
```

### 포트 변경

기본 포트는 5000입니다. 변경하려면:

```python
app.run(debug=True, host='0.0.0.0', port=8080)  # 8080으로 변경
```

### 기업 목록 추가

`web_app.py`의 `COMPANY_CODES` 딕셔너리에 추가:

```python
COMPANY_CODES = {
    '삼성전자': '00126380',
    'SK하이닉스': '00164779',
    # 새 기업 추가
    '새로운기업': '12345678',
}
```

---

## 🔧 문제 해결

### 1. "ERR_CONNECTION_REFUSED" 오류

**원인**: 웹 서버가 실행되지 않음

**해결**:
```bash
python web_app.py
```

### 2. "ModuleNotFoundError: No module named 'flask'"

**원인**: Flask가 설치되지 않음

**해결**:
```bash
pip install flask
```

### 3. "Address already in use" 오류

**원인**: 5000 포트가 이미 사용 중

**해결**:
```bash
# 다른 포트 사용
# web_app.py에서 port=5001로 변경
```

또는 기존 프로세스 종료:
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID [PID번호] /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

### 4. 분석이 너무 느림

**원인**: 네트워크 또는 API 응답 지연

**확인 사항**:
- 인터넷 연결 확인
- API 키 유효성 확인
- OpenDart API 서버 상태 확인

---

## 🌟 고급 기능

### 1. HTTPS 사용

```python
# SSL 인증서 필요
app.run(
    debug=False,
    host='0.0.0.0',
    port=443,
    ssl_context=('cert.pem', 'key.pem')
)
```

### 2. 외부 접속 허용

```python
# 0.0.0.0으로 설정하면 외부에서 접속 가능
app.run(debug=True, host='0.0.0.0', port=5000)
```

접속 주소:
```
http://[서버IP]:5000
```

### 3. 프로덕션 배포

개발 서버 대신 Gunicorn 사용:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

---

## 📱 모바일 지원

웹 인터페이스는 반응형으로 설계되어 모바일에서도 사용 가능합니다.

**모바일 접속**:
1. PC와 같은 Wi-Fi 네트워크 연결
2. PC의 IP 주소 확인
3. 모바일 브라우저에서 `http://[PC_IP]:5000` 접속

---

## 🎨 커스터마이징

### 색상 테마 변경

`templates/financial_analysis.html`의 CSS 수정:

```css
/* 메인 그라데이션 */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* 버튼 색상 */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### 로고 추가

```html
<div class="header">
    <img src="/static/logo.png" alt="Logo" style="height: 50px;">
    <h1>📊 재무제표 AI 분석 시스템</h1>
</div>
```

---

## 📊 API 엔드포인트

### POST /api/analyze

재무제표 분석 요청

**Request:**
```json
{
    "corp_code": "00126380",
    "bsns_year": "2018",
    "reprt_code": "11011",
    "company_name": "삼성전자"
}
```

**Response:**
```json
{
    "success": true,
    "key_metrics": {...},
    "financial_ratios": {...},
    "analysis": "...",
    "company_name": "삼성전자",
    "year": "2018",
    "report_type": "사업보고서"
}
```

### POST /api/question

질의응답 요청

**Request:**
```json
{
    "question": "이 회사의 재무 건전성은?",
    "financial_data": {...},
    "context": "회사명: 삼성전자"
}
```

**Response:**
```json
{
    "success": true,
    "answer": "..."
}
```

---

## 🔒 보안 고려사항

### 1. API 키 보호

프로덕션 환경에서는 환경 변수 사용:

```python
import os
OPENDART_API_KEY = os.getenv('OPENDART_API_KEY')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
```

### 2. CORS 설정

다른 도메인에서 접근 허용:

```python
from flask_cors import CORS
CORS(app)
```

### 3. Rate Limiting

과도한 요청 방지:

```python
from flask_limiter import Limiter
limiter = Limiter(app, default_limits=["100 per hour"])
```

---

## 📈 성능 최적화

### 1. 캐싱

```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@cache.cached(timeout=3600)
def get_financial_data(...):
    ...
```

### 2. 비동기 처리

```python
from threading import Thread

def async_analysis(data):
    # 백그라운드에서 분석
    pass

Thread(target=async_analysis, args=(data,)).start()
```

---

## 🎯 다음 단계

1. **데이터베이스 연동** - 분석 결과 저장
2. **사용자 인증** - 로그인 기능
3. **히스토리 관리** - 과거 분석 조회
4. **차트 추가** - 시각화 기능
5. **PDF 리포트** - 다운로드 기능

---

## 📚 추가 리소스

- [Flask 공식 문서](https://flask.palletsprojects.com/)
- [HTML/CSS 튜토리얼](https://www.w3schools.com/)
- [JavaScript 가이드](https://developer.mozilla.org/ko/docs/Web/JavaScript)

---

**웹 서버로 더 편리하게 재무 분석을 시작하세요! 🚀**


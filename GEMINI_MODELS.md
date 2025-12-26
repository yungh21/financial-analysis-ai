# Gemini 모델 가이드

이 프로젝트는 Google의 최신 **Gemini 2.0 Flash** 모델을 사용합니다.

## 🚀 현재 사용 모델

**Gemini 2.5 Flash** ⭐
- 모델명: `gemini-2.5-flash`
- 특징: 최신 Gemini 2.5 기술, 매우 빠른 응답 속도, 최고 수준의 분석 능력
- 상태: 안정 버전 (Stable)
- 출시: 2024년 12월

## 📊 사용 가능한 모델

### 1. Gemini 2.5 Flash (권장) ⭐⭐⭐
```python
gemini_analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-2.5-flash')
```

**특징:**
- ✅ 최신 Gemini 2.5 기술 (2024년 12월)
- ✅ 매우 빠른 응답 속도 (2배 향상)
- ✅ 최고 수준의 한국어 이해력
- ✅ 가장 정확한 재무 분석
- ✅ 안정 버전 (Stable)

**장점:**
- 최신 AI 기술 적용
- 가장 깊이 있는 분석
- 최고 수준의 추론 능력
- 안정적인 API

**단점:**
- 없음 (현재 최고의 선택)

---

### 2. Gemini 2.0 Flash
```python
gemini_analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-2.0-flash-exp')
```

**특징:**
- ✅ Gemini 2.0 기술
- ✅ 빠른 응답 속도
- ✅ 향상된 한국어 이해력
- ⚠️ 실험 버전 (Experimental)

**장점:**
- 2.0 기술 적용
- 좋은 분석 품질

**단점:**
- 실험 버전으로 API가 변경될 수 있음
- 2.5보다 성능이 낮음

---

### 3. Gemini 1.5 Flash
```python
gemini_analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-1.5-flash')
```

**특징:**
- ✅ 안정적인 버전
- ✅ 빠른 응답 속도
- ✅ 무료 할당량 제공
- ✅ 프로덕션 환경에 적합

**장점:**
- 검증된 안정성
- 빠른 처리 속도
- 비용 효율적

**단점:**
- 2.5/2.0 대비 분석 깊이가 낮음

---

### 4. Gemini 1.5 Pro
```python
gemini_analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-1.5-pro')
```

**특징:**
- ✅ 가장 강력한 1.5 모델
- ✅ 더 깊이 있는 분석
- ✅ 복잡한 추론 가능
- ⚠️ 응답 속도가 다소 느림

**장점:**
- 최고 수준의 분석 품질
- 복잡한 재무 분석에 적합
- 긴 컨텍스트 처리

**단점:**
- Flash 대비 느린 속도
- 비용이 더 높음

---

## 🔧 모델 변경 방법

### 방법 1: 코드에서 직접 변경

```python
from gemini_analyzer import GeminiFinancialAnalyzer

# Gemini 2.0 Flash 사용 (기본값)
analyzer = GeminiFinancialAnalyzer(api_key)

# 또는 명시적으로 지정
analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-2.0-flash-exp')

# Gemini 1.5 Flash 사용
analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-1.5-flash')

# Gemini 1.5 Pro 사용
analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-1.5-pro')
```

### 방법 2: config.py에서 변경

`config.py` 파일을 열고 다음 부분을 수정:

```python
# Gemini 모델 설정
GEMINI_MODEL = 'gemini-2.0-flash-exp'  # 원하는 모델로 변경
```

그리고 코드에서:

```python
from config import GEMINI_API_KEY, GEMINI_MODEL
from gemini_analyzer import GeminiFinancialAnalyzer

analyzer = GeminiFinancialAnalyzer(GEMINI_API_KEY, model_name=GEMINI_MODEL)
```

### 방법 3: 환경 변수 사용

```bash
# Windows
set GEMINI_MODEL=gemini-1.5-flash

# Linux/Mac
export GEMINI_MODEL=gemini-1.5-flash
```

---

## 📈 모델 비교

| 특성 | Gemini 2.5 Flash | Gemini 2.0 Flash | Gemini 1.5 Flash | Gemini 1.5 Pro |
|------|------------------|------------------|------------------|----------------|
| **속도** | ⚡⚡⚡⚡ 초고속 | ⚡⚡⚡ 매우 빠름 | ⚡⚡⚡ 매우 빠름 | ⚡⚡ 보통 |
| **분석 깊이** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **안정성** | ✅ 안정 | ⚠️ 실험 버전 | ✅ 안정 | ✅ 안정 |
| **비용** | 💰 저렴 | 💰 저렴 | 💰 저렴 | 💰💰 보통 |
| **한국어** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **추천 용도** | 모든 분석 ⭐ | 일반 분석 | 빠른 분석 | 심층 분석 |

---

## 💡 사용 시나리오별 추천

### 모든 재무 분석 (가장 권장) ⭐
```python
# Gemini 2.5 Flash 권장
analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-2.5-flash')
```
- 모든 재무제표 분석에 최적
- 빠르면서도 정확한 분석
- 최신 AI 기술 + 안정성

### 프로덕션 환경 (안정성 중시)
```python
# Gemini 1.5 Flash 권장
analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-1.5-flash')
```
- 서비스 운영 환경
- 안정성이 중요한 경우
- 검증된 모델 필요

### 심층 분석 (품질 중시)
```python
# Gemini 1.5 Pro 권장
analyzer = GeminiFinancialAnalyzer(api_key, model_name='gemini-1.5-pro')
```
- 투자 의사결정
- 상세한 재무 분석
- 복잡한 비교 분석

---

## 🔍 Gemini 2.5의 새로운 기능

### 1. 최고 수준의 추론 능력
- 가장 정확한 재무 비율 해석
- 복잡한 재무 구조 완벽 이해
- 산업별 벤치마킹 최적화
- 다단계 추론 능력 향상

### 2. 최고의 한국어 지원
- 가장 자연스러운 한국어 생성
- 재무 용어 완벽한 이해
- 뛰어난 문맥 파악 능력
- 전문 용어 정확한 사용

### 3. 초고속 응답 속도
- 2.0 대비 2배 빠른 처리
- 실시간 분석 최적화
- 대화형 Q&A 완벽 지원
- 대용량 데이터 빠른 처리

---

## ⚙️ 고급 설정

### 생성 파라미터 커스터마이징

```python
import google.generativeai as genai

# 모델 초기화 시 파라미터 설정
generation_config = {
    'temperature': 0.7,        # 창의성 (0.0 ~ 1.0)
    'top_p': 0.95,            # 다양성
    'top_k': 40,              # 선택 폭
    'max_output_tokens': 2048, # 최대 출력 길이
}

model = genai.GenerativeModel(
    'gemini-2.0-flash-exp',
    generation_config=generation_config
)
```

### 안전 설정

```python
safety_settings = [
    {
        "category": "HARM_CATEGORY_HARASSMENT",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
    {
        "category": "HARM_CATEGORY_HATE_SPEECH",
        "threshold": "BLOCK_MEDIUM_AND_ABOVE"
    },
]

model = genai.GenerativeModel(
    'gemini-2.0-flash-exp',
    safety_settings=safety_settings
)
```

---

## 📊 비용 정보

### 무료 할당량 (2024년 기준)

**Gemini 2.0 Flash:**
- 분당 15 요청
- 일일 1,500 요청
- 월간 무료

**Gemini 1.5 Flash:**
- 분당 15 요청
- 일일 1,500 요청
- 월간 무료

**Gemini 1.5 Pro:**
- 분당 2 요청
- 일일 50 요청
- 월간 무료

### 유료 플랜
자세한 가격은 [Google AI Pricing](https://ai.google.dev/pricing)을 참조하세요.

---

## 🐛 문제 해결

### 모델을 찾을 수 없음
```
Error: Model not found: gemini-2.0-flash-exp
```

**해결 방법:**
1. API 키가 최신 모델에 접근 권한이 있는지 확인
2. 안정 버전으로 변경: `gemini-1.5-flash`
3. google-generativeai 패키지 업데이트:
   ```bash
   pip install --upgrade google-generativeai
   ```

### 할당량 초과
```
Error: Resource exhausted
```

**해결 방법:**
1. 요청 빈도 줄이기
2. 다음 날까지 대기
3. 유료 플랜 고려

---

## 📚 추가 리소스

- [Google AI Studio](https://makersuite.google.com/)
- [Gemini API 문서](https://ai.google.dev/docs)
- [Python SDK 문서](https://github.com/google/generative-ai-python)

---

## 🎯 권장 사항

**이 프로젝트의 기본 설정:**
- ✅ **Gemini 2.5 Flash** 사용 (최신 기술) ⭐
- ✅ 최고 속도와 최고 품질의 완벽한 조합
- ✅ 한국어 재무 분석에 최적화
- ✅ 안정적인 버전으로 프로덕션 환경에도 적합

**대부분의 경우:**
- Gemini 2.5 Flash 사용 (기본값, 최고의 선택)

**실험적 기능 체험:**
- Gemini 2.0 Flash 사용

**레거시 환경:**
- Gemini 1.5 Flash 또는 1.5 Pro 사용

---

**Happy Analyzing with Gemini 2.5! 🚀✨**


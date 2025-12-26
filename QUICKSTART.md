# 빠른 시작 가이드 ⚡

5분 안에 OpenDart & Gemini 재무제표 분석 시스템을 시작해보세요!

## 1단계: 설치 (1분)

```bash
# 패키지 설치
pip install -r requirements.txt
```

## 2단계: API 키 설정 (2분)

### OpenDart API 키 발급
1. https://opendart.fss.or.kr/ 접속
2. 회원가입 후 로그인
3. "인증키 신청/관리" 메뉴에서 API 키 발급

### Gemini API 키 발급
1. https://makersuite.google.com/app/apikey 접속
2. Google 계정으로 로그인
3. "Create API Key" 클릭

### API 키 입력
`main.py` 파일을 열고 다음 부분을 수정:

```python
OPENDART_API_KEY = "여기에_발급받은_OpenDart_키_입력"
GEMINI_API_KEY = "여기에_발급받은_Gemini_키_입력"
```

## 3단계: 실행 (2분)

### 방법 1: 메인 프로그램 실행

```bash
python main.py
```

메뉴에서 `1`을 선택하여 삼성전자 예제를 실행하세요!

### 방법 2: 간단한 예제 실행

```bash
python example_simple.py
```

### 방법 3: 비교 분석 실행

```bash
python example_comparison.py
```

## 결과 확인

프로그램이 다음과 같은 정보를 출력합니다:

✅ **재무상태표**: 자산, 부채, 자본 정보  
✅ **손익계산서**: 매출액, 영업이익, 당기순이익  
✅ **재무 비율**: 유동비율, 부채비율, ROE, ROA 등  
✅ **AI 분석**: Gemini가 생성한 전문적인 재무 분석  

## 다음 단계

더 많은 기능을 알아보려면:
- 📖 [README.md](README.md) - 전체 프로젝트 개요
- 📚 [USAGE_GUIDE.md](USAGE_GUIDE.md) - 상세 사용 가이드
- 💻 코드 예제 파일들 확인

## 문제가 발생했나요?

### API 키 오류
```
❌ "등록되지 않은 키입니다"
```
→ API 키를 다시 확인하세요 (40자리 문자열)

### 데이터 없음
```
❌ "조회된 데이타가 없습니다"
```
→ 고유번호와 연도를 확인하세요 (2015년 이후만 가능)

### 네트워크 오류
```
❌ "API 요청 실패"
```
→ 인터넷 연결을 확인하세요

---

**즐거운 재무 분석 되세요! 📊✨**


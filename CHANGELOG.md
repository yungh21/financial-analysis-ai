# 변경 이력 (Changelog)

## [1.2.0] - 2024-12-26

### ⭐⭐⭐ 주요 업데이트: Gemini 2.5 Flash 지원

#### 추가된 기능
- ✅ **Gemini 2.5 Flash 모델 지원** - Google의 최신 AI 모델 적용 (2024년 12월)
- ✅ **2배 빠른 응답 속도** - Gemini 2.0 대비 성능 향상
- ✅ **최고 수준의 분석 품질** - 가장 정확한 재무 분석
- ✅ **안정 버전** - 프로덕션 환경에 적합

#### 변경된 사항
- 🔄 기본 모델을 `gemini-2.0-flash-exp`에서 `gemini-2.5-flash`로 변경
- 🔄 모든 예제 스크립트에서 Gemini 2.5 Flash 사용
- 🔄 GEMINI_MODELS.md 문서 업데이트

#### 파일 수정
- `gemini_analyzer.py` - 기본 모델을 2.5 Flash로 변경
- `main.py` - Gemini 2.5 Flash 적용
- `example_simple.py` - Gemini 2.5 Flash 적용
- `example_comparison.py` - Gemini 2.5 Flash 적용
- `config.py` - 기본 모델 설정 변경
- `README.md` - Gemini 2.5 정보 추가
- `GEMINI_MODELS.md` - 2.5 Flash 상세 정보 추가
- `CHANGELOG.md` - 변경 이력 업데이트

---

## [1.1.0] - 2024-12-26

### ⭐ 주요 업데이트: Gemini 2.0 Flash 지원

#### 추가된 기능
- ✅ **Gemini 2.0 Flash 모델 지원** - Google의 최신 AI 모델 적용
- ✅ **다중 모델 선택 기능** - 2.0 Flash, 1.5 Flash, 1.5 Pro 중 선택 가능
- ✅ **향상된 한국어 분석** - Gemini 2.0의 개선된 한국어 이해력
- ✅ **모델 가이드 문서** - GEMINI_MODELS.md 추가

#### 변경된 사항
- 🔄 `GeminiFinancialAnalyzer` 클래스에 `model_name` 파라미터 추가
- 🔄 기본 모델을 `gemini-pro`에서 `gemini-2.0-flash-exp`로 변경
- 🔄 모든 예제 스크립트에서 Gemini 2.0 Flash 사용
- 🔄 config.py에 GEMINI_MODEL 설정 추가

#### 파일 수정
- `gemini_analyzer.py` - 모델 선택 기능 추가
- `main.py` - Gemini 2.0 Flash 적용
- `example_simple.py` - Gemini 2.0 Flash 적용
- `example_comparison.py` - Gemini 2.0 Flash 적용
- `config.py` - 모델 설정 추가
- `README.md` - Gemini 2.0 정보 추가
- `SUMMARY.md` - 최신 정보 반영

#### 새로운 문서
- `GEMINI_MODELS.md` - Gemini 모델 상세 가이드
- `CHANGELOG.md` - 변경 이력 (현재 파일)

---

## [1.0.0] - 2024-12-26

### 🎉 초기 릴리스

#### 핵심 기능
- ✅ OpenDart API 연동
  - 단일회사 주요계정 조회
  - 재무제표 데이터 파싱
  - 연결/개별 재무제표 지원

- ✅ 재무 분석
  - 주요 지표 자동 추출
  - 6개 재무 비율 계산
  - 유동비율, 부채비율, 영업이익률, 순이익률, ROE, ROA

- ✅ Gemini AI 분석
  - 재무 건전성 평가
  - 수익성 분석
  - 기간별 비교 분석
  - 대화형 Q&A

- ✅ 사용자 인터페이스
  - 대화형 메뉴 시스템
  - 예제 실행
  - 결과 저장

#### 생성된 파일

**핵심 모듈 (2개)**
- `opendart_client.py` - OpenDart API 클라이언트
- `gemini_analyzer.py` - Gemini AI 분석기

**실행 스크립트 (3개)**
- `main.py` - 대화형 메인 프로그램
- `example_simple.py` - 간단한 사용 예제
- `example_comparison.py` - 기간별 비교 분석

**설정 파일 (3개)**
- `config.py` - API 키 및 설정
- `requirements.txt` - 패키지 의존성
- `.gitignore` - Git 무시 파일

**문서 파일 (6개)**
- `README.md` - 프로젝트 개요
- `QUICKSTART.md` - 빠른 시작 가이드
- `USAGE_GUIDE.md` - 상세 사용 가이드
- `API_REFERENCE.md` - API 레퍼런스
- `PROJECT_STRUCTURE.md` - 프로젝트 구조
- `SUMMARY.md` - 프로젝트 요약

---

## 향후 계획

### [1.2.0] - 계획 중
- 📊 데이터 시각화 기능
- 💾 데이터베이스 연동
- 📈 차트 생성 기능
- 📧 이메일 리포트

### [2.0.0] - 장기 계획
- 🌐 웹 대시보드
- 🤖 자동화 스케줄러
- 📊 산업별 벤치마킹
- 🔮 예측 모델링

---

## 버전 관리 규칙

이 프로젝트는 [Semantic Versioning](https://semver.org/)을 따릅니다.

- **Major (X.0.0)**: 호환성이 깨지는 변경
- **Minor (0.X.0)**: 새로운 기능 추가 (하위 호환)
- **Patch (0.0.X)**: 버그 수정 (하위 호환)

---

## 기여 방법

변경 사항을 제안하거나 버그를 발견하셨나요?

1. GitHub Issues에 등록
2. Pull Request 제출
3. 상세한 설명과 함께 제출

---

**최신 버전: 1.1.0** 🚀

**주요 특징: Gemini 2.0 Flash 지원** ⭐


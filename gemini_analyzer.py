"""
Gemini API를 활용한 재무제표 분석
"""
import google.generativeai as genai
from typing import Dict, List
import json


class GeminiFinancialAnalyzer:
    """Gemini API를 사용한 재무 분석기"""
    
    def __init__(self, api_key: str, model_name: str = 'gemini-2.5-flash'):
        """
        Args:
            api_key: Gemini API 키
            model_name: 사용할 모델 이름 (기본값: gemini-2.5-flash)
                - gemini-2.5-flash: 최신 Gemini 2.5 Flash (권장) ⭐
                - gemini-2.0-flash-exp: Gemini 2.0 Flash (실험 버전)
                - gemini-1.5-flash: Gemini 1.5 Flash
                - gemini-1.5-pro: Gemini 1.5 Pro
        """
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)
        self.model_name = model_name
    
    def analyze_financial_data(
        self,
        company_name: str,
        year: str,
        report_type: str,
        key_metrics: Dict,
        financial_ratios: Dict
    ) -> str:
        """
        재무 데이터를 분석하여 인사이트 제공
        
        Args:
            company_name: 회사명
            year: 사업연도
            report_type: 보고서 유형
            key_metrics: 주요 재무 지표
            financial_ratios: 재무 비율
            
        Returns:
            분석 결과 텍스트
        """
        # 프롬프트 구성
        prompt = self._create_analysis_prompt(
            company_name, year, report_type, key_metrics, financial_ratios
        )
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"분석 중 오류 발생: {str(e)}"
    
    def _create_analysis_prompt(
        self,
        company_name: str,
        year: str,
        report_type: str,
        key_metrics: Dict,
        financial_ratios: Dict
    ) -> str:
        """분석용 프롬프트 생성"""
        
        # 주요 지표 포맷팅
        metrics_text = "**주요 재무 지표:**\n"
        for key, value in key_metrics.items():
            if isinstance(value, dict):
                amount = value.get('thstrm_amount', 'N/A')
                metrics_text += f"- {key}: {amount} {value.get('currency', 'KRW')}\n"
        
        # 재무 비율 포맷팅
        ratios_text = "\n**재무 비율:**\n"
        for key, value in financial_ratios.items():
            ratios_text += f"- {key}: {value}%\n"
        
        prompt = f"""
당신은 전문 재무 분석가입니다. 다음 재무 데이터를 분석하여 상세한 인사이트를 제공해주세요.

**회사 정보:**
- 회사명: {company_name}
- 사업연도: {year}
- 보고서 유형: {report_type}

{metrics_text}
{ratios_text}

**분석 요청 사항:**
1. 재무 건전성 평가 (유동비율, 부채비율 등)
2. 수익성 분석 (영업이익률, 순이익률, ROE, ROA 등)
3. 전년 대비 변화 추이 (가능한 경우)
4. 강점과 약점
5. 투자자 관점에서의 종합 의견

한국어로 상세하고 전문적인 분석을 제공해주세요.
"""
        return prompt
    
    def compare_periods(
        self,
        company_name: str,
        current_data: Dict,
        previous_data: Dict
    ) -> str:
        """
        기간별 재무 데이터 비교 분석
        
        Args:
            company_name: 회사명
            current_data: 당기 데이터
            previous_data: 전기 데이터
            
        Returns:
            비교 분석 결과
        """
        prompt = f"""
당신은 전문 재무 분석가입니다. {company_name}의 기간별 재무 데이터를 비교 분석해주세요.

**당기 데이터:**
{json.dumps(current_data, ensure_ascii=False, indent=2)}

**전기 데이터:**
{json.dumps(previous_data, ensure_ascii=False, indent=2)}

**분석 요청 사항:**
1. 주요 계정의 증감 분석
2. 성장률 계산 및 평가
3. 재무 구조 변화
4. 수익성 변화
5. 종합 평가 및 향후 전망

한국어로 상세하고 전문적인 비교 분석을 제공해주세요.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"비교 분석 중 오류 발생: {str(e)}"
    
    def generate_summary(
        self,
        company_name: str,
        parsed_data: Dict,
        fs_type: str = 'CFS'
    ) -> str:
        """
        재무제표 전체 요약
        
        Args:
            company_name: 회사명
            parsed_data: 파싱된 재무 데이터
            fs_type: 'CFS' 또는 'OFS'
            
        Returns:
            요약 텍스트
        """
        fs_name = "연결재무제표" if fs_type == 'CFS' else "재무제표"
        
        prompt = f"""
당신은 전문 재무 분석가입니다. {company_name}의 {fs_name} 데이터를 요약해주세요.

**재무 데이터:**
{json.dumps(parsed_data.get(fs_type, {}), ensure_ascii=False, indent=2)}

**요청 사항:**
1. 재무상태표 주요 항목 요약
2. 손익계산서 주요 항목 요약
3. 핵심 포인트 3가지
4. 한 문장으로 요약

간결하고 명확한 한국어로 작성해주세요.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"요약 생성 중 오류 발생: {str(e)}"
    
    def answer_question(
        self,
        question: str,
        financial_data: Dict,
        context: str = ""
    ) -> str:
        """
        재무 데이터 기반 질의응답
        
        Args:
            question: 사용자 질문
            financial_data: 재무 데이터
            context: 추가 컨텍스트
            
        Returns:
            답변
        """
        prompt = f"""
당신은 전문 재무 분석가입니다. 다음 재무 데이터를 참고하여 질문에 답변해주세요.

**재무 데이터:**
{json.dumps(financial_data, ensure_ascii=False, indent=2)}

{f"**추가 정보:**\n{context}\n" if context else ""}

**질문:**
{question}

한국어로 정확하고 전문적인 답변을 제공해주세요.
"""
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"답변 생성 중 오류 발생: {str(e)}"


"""
OpenDart API 클라이언트
단일회사 주요계정 조회 기능 구현
"""
import requests
from typing import Dict, List, Optional
import json


class OpenDartClient:
    """OpenDart API 클라이언트"""
    
    BASE_URL = "https://opendart.fss.or.kr/api"
    
    def __init__(self, api_key: str):
        """
        Args:
            api_key: OpenDart API 인증키 (40자리)
        """
        self.api_key = api_key
        
    def get_financial_statement(
        self,
        corp_code: str,
        bsns_year: str,
        reprt_code: str
    ) -> Dict:
        """
        단일회사 주요계정 조회
        
        Args:
            corp_code: 고유번호 (8자리)
            bsns_year: 사업연도 (4자리, 2015년 이후)
            reprt_code: 보고서 코드
                - 11013: 1분기보고서
                - 11012: 반기보고서
                - 11014: 3분기보고서
                - 11011: 사업보고서
                
        Returns:
            API 응답 딕셔너리
        """
        url = f"{self.BASE_URL}/fnlttSinglAcnt.json"
        
        params = {
            'crtfc_key': self.api_key,
            'corp_code': corp_code,
            'bsns_year': bsns_year,
            'reprt_code': reprt_code
        }
        
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            # 상태 코드 확인
            if data.get('status') != '000':
                raise Exception(f"API Error: {data.get('message')} (status: {data.get('status')})")
            
            return data
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"API 요청 실패: {str(e)}")
    
    def parse_financial_data(self, api_response: Dict) -> Dict[str, Dict]:
        """
        재무제표 데이터를 구조화
        
        Args:
            api_response: API 응답 데이터
            
        Returns:
            구조화된 재무 데이터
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
        """
        result = {
            'CFS': {'BS': {}, 'IS': {}},  # 연결재무제표
            'OFS': {'BS': {}, 'IS': {}}   # 재무제표
        }
        
        if 'list' not in api_response:
            return result
        
        for item in api_response['list']:
            fs_div = item.get('fs_div')  # CFS or OFS
            sj_div = item.get('sj_div')  # BS or IS
            account_nm = item.get('account_nm')  # 계정명
            
            if fs_div in result and sj_div in result[fs_div]:
                result[fs_div][sj_div][account_nm] = {
                    'rcept_no': item.get('rcept_no'),
                    'stock_code': item.get('stock_code'),
                    'fs_nm': item.get('fs_nm'),
                    'sj_nm': item.get('sj_nm'),
                    'thstrm_nm': item.get('thstrm_nm'),
                    'thstrm_dt': item.get('thstrm_dt'),
                    'thstrm_amount': item.get('thstrm_amount'),
                    'frmtrm_nm': item.get('frmtrm_nm'),
                    'frmtrm_dt': item.get('frmtrm_dt'),
                    'frmtrm_amount': item.get('frmtrm_amount'),
                    'bfefrmtrm_nm': item.get('bfefrmtrm_nm'),
                    'bfefrmtrm_dt': item.get('bfefrmtrm_dt'),
                    'bfefrmtrm_amount': item.get('bfefrmtrm_amount'),
                    'currency': item.get('currency'),
                    'ord': item.get('ord')
                }
        
        return result
    
    def get_report_type_name(self, reprt_code: str) -> str:
        """보고서 코드를 이름으로 변환"""
        report_types = {
            '11013': '1분기보고서',
            '11012': '반기보고서',
            '11014': '3분기보고서',
            '11011': '사업보고서'
        }
        return report_types.get(reprt_code, '알 수 없음')
    
    def format_amount(self, amount_str: str) -> Optional[float]:
        """금액 문자열을 숫자로 변환"""
        if not amount_str:
            return None
        try:
            # 쉼표 제거 후 숫자로 변환
            return float(amount_str.replace(',', ''))
        except (ValueError, AttributeError):
            return None
    
    def get_key_metrics(self, parsed_data: Dict, fs_type: str = 'CFS') -> Dict:
        """
        주요 재무 지표 추출
        
        Args:
            parsed_data: parse_financial_data()의 결과
            fs_type: 'CFS'(연결) 또는 'OFS'(개별)
            
        Returns:
            주요 지표 딕셔너리
        """
        bs = parsed_data.get(fs_type, {}).get('BS', {})
        is_data = parsed_data.get(fs_type, {}).get('IS', {})
        
        metrics = {}
        
        # 재무상태표 주요 항목
        if '자산총계' in bs:
            metrics['총자산'] = bs['자산총계']
        if '부채총계' in bs:
            metrics['총부채'] = bs['부채총계']
        if '자본총계' in bs:
            metrics['총자본'] = bs['자본총계']
        if '유동자산' in bs:
            metrics['유동자산'] = bs['유동자산']
        if '유동부채' in bs:
            metrics['유동부채'] = bs['유동부채']
            
        # 손익계산서 주요 항목
        if '매출액' in is_data:
            metrics['매출액'] = is_data['매출액']
        if '영업이익' in is_data:
            metrics['영업이익'] = is_data['영업이익']
        if '당기순이익(손실)' in is_data:
            metrics['당기순이익'] = is_data['당기순이익(손실)']
            
        return metrics
    
    def calculate_financial_ratios(self, parsed_data: Dict, fs_type: str = 'CFS') -> Dict:
        """
        재무 비율 계산
        
        Args:
            parsed_data: parse_financial_data()의 결과
            fs_type: 'CFS'(연결) 또는 'OFS'(개별)
            
        Returns:
            재무 비율 딕셔너리
        """
        bs = parsed_data.get(fs_type, {}).get('BS', {})
        is_data = parsed_data.get(fs_type, {}).get('IS', {})
        
        ratios = {}
        
        # 유동비율 = (유동자산 / 유동부채) * 100
        if '유동자산' in bs and '유동부채' in bs:
            current_assets = self.format_amount(bs['유동자산'].get('thstrm_amount'))
            current_liabilities = self.format_amount(bs['유동부채'].get('thstrm_amount'))
            if current_assets and current_liabilities and current_liabilities != 0:
                ratios['유동비율'] = round((current_assets / current_liabilities) * 100, 2)
        
        # 부채비율 = (총부채 / 총자본) * 100
        if '부채총계' in bs and '자본총계' in bs:
            total_liabilities = self.format_amount(bs['부채총계'].get('thstrm_amount'))
            total_equity = self.format_amount(bs['자본총계'].get('thstrm_amount'))
            if total_liabilities and total_equity and total_equity != 0:
                ratios['부채비율'] = round((total_liabilities / total_equity) * 100, 2)
        
        # 영업이익률 = (영업이익 / 매출액) * 100
        if '영업이익' in is_data and '매출액' in is_data:
            operating_profit = self.format_amount(is_data['영업이익'].get('thstrm_amount'))
            revenue = self.format_amount(is_data['매출액'].get('thstrm_amount'))
            if operating_profit and revenue and revenue != 0:
                ratios['영업이익률'] = round((operating_profit / revenue) * 100, 2)
        
        # 순이익률 = (당기순이익 / 매출액) * 100
        if '당기순이익(손실)' in is_data and '매출액' in is_data:
            net_profit = self.format_amount(is_data['당기순이익(손실)'].get('thstrm_amount'))
            revenue = self.format_amount(is_data['매출액'].get('thstrm_amount'))
            if net_profit and revenue and revenue != 0:
                ratios['순이익률'] = round((net_profit / revenue) * 100, 2)
        
        # ROE = (당기순이익 / 총자본) * 100
        if '당기순이익(손실)' in is_data and '자본총계' in bs:
            net_profit = self.format_amount(is_data['당기순이익(손실)'].get('thstrm_amount'))
            total_equity = self.format_amount(bs['자본총계'].get('thstrm_amount'))
            if net_profit and total_equity and total_equity != 0:
                ratios['ROE'] = round((net_profit / total_equity) * 100, 2)
        
        # ROA = (당기순이익 / 총자산) * 100
        if '당기순이익(손실)' in is_data and '자산총계' in bs:
            net_profit = self.format_amount(is_data['당기순이익(손실)'].get('thstrm_amount'))
            total_assets = self.format_amount(bs['자산총계'].get('thstrm_amount'))
            if net_profit and total_assets and total_assets != 0:
                ratios['ROA'] = round((net_profit / total_assets) * 100, 2)
        
        return ratios


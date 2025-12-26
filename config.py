"""
설정 파일
API 키와 기타 설정을 관리합니다.
"""
import os

# OpenDart API 설정
OPENDART_API_KEY = os.getenv('OPENDART_API_KEY', 'ce1fd4de47dc67bc8060cb6d42b97fb79663aed1')

# Gemini API 설정
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'AIzaSyCzEaYEDNFoU_TJamkwvbmwKva1v67SeIY')

# Gemini 모델 설정
GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')  # 최신 Gemini 2.5 Flash ⭐
# 사용 가능한 모델:
# - gemini-2.5-flash: Gemini 2.5 Flash (최신, 권장) ⭐
# - gemini-2.0-flash-exp: Gemini 2.0 Flash (실험 버전)
# - gemini-1.5-flash: Gemini 1.5 Flash (안정 버전)
# - gemini-1.5-pro: Gemini 1.5 Pro (고급 버전)

# 보고서 코드
REPORT_CODES = {
    '1분기': '11013',
    '반기': '11012',
    '3분기': '11014',
    '사업': '11011'
}

# 주요 기업 고유번호 (예시)
COMPANY_CODES = {
    '삼성전자': '00126380',
    'SK하이닉스': '00164779',
    'LG전자': '00401731',
    '현대자동차': '00164742',
    'NAVER': '00181485',
    '카카오': '00240871',
}

# API 요청 설정
REQUEST_TIMEOUT = 30  # 초
MAX_RETRIES = 3

# 출력 설정
DISPLAY_CURRENCY = 'KRW'
DECIMAL_PLACES = 2

# 파일 저장 설정
DEFAULT_OUTPUT_DIR = 'output'
DEFAULT_REPORT_FILENAME = 'financial_report.json'


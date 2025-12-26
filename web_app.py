"""
Flask 웹 애플리케이션
OpenDart & Gemini 재무제표 분석 웹 인터페이스
"""
from flask import Flask, render_template, request, jsonify
from opendart_client import OpenDartClient
from gemini_analyzer import GeminiFinancialAnalyzer
import json

# Flask 앱 초기화
app = Flask(__name__)

# API 키 설정
OPENDART_API_KEY = "ce1fd4de47dc67bc8060cb6d42b97fb79663aed1"
GEMINI_API_KEY = "AIzaSyCzEaYEDNFoU_TJamkwvbmwKva1v67SeIY"

# 클라이언트 초기화
dart_client = OpenDartClient(OPENDART_API_KEY)
gemini_analyzer = GeminiFinancialAnalyzer(GEMINI_API_KEY, model_name='gemini-2.5-flash')

# 전체 기업 목록 로드
import os
if os.path.exists('companies.json'):
    with open('companies.json', 'r', encoding='utf-8') as f:
        ALL_COMPANIES = json.load(f)
    # 이름으로 정렬
    ALL_COMPANIES = sorted(ALL_COMPANIES, key=lambda x: x['name'])
    print(f"✅ {len(ALL_COMPANIES)}개 기업 로드 완료")
else:
    # 기본 주요 기업
    ALL_COMPANIES = [
        {'name': '삼성전자', 'corp_code': '00126380', 'stock_code': '005930'},
        {'name': 'SK하이닉스', 'corp_code': '00164779', 'stock_code': '000660'},
        {'name': 'LG전자', 'corp_code': '00401731', 'stock_code': '066570'},
        {'name': '현대자동차', 'corp_code': '00164742', 'stock_code': '005380'},
        {'name': 'NAVER', 'corp_code': '00181485', 'stock_code': '035420'},
        {'name': '카카오', 'corp_code': '00240871', 'stock_code': '035720'},
    ]
    print("⚠️ companies.json 없음 - 기본 기업만 로드")

# 딕셔너리 형태로 변환 (하위 호환성)
COMPANY_CODES = {comp['name']: comp['corp_code'] for comp in ALL_COMPANIES}

# 보고서 코드
REPORT_CODES = {
    '1분기보고서': '11013',
    '반기보고서': '11012',
    '3분기보고서': '11014',
    '사업보고서': '11011'
}


@app.route('/')
def index():
    """메인 페이지"""
    return render_template('financial_analysis.html', 
                         companies=ALL_COMPANIES,
                         report_types=REPORT_CODES)


@app.route('/api/analyze', methods=['POST'])
def analyze():
    """재무제표 분석 API"""
    try:
        data = request.json
        corp_code = data.get('corp_code')
        bsns_year = data.get('bsns_year')
        reprt_code = data.get('reprt_code')
        company_name = data.get('company_name', '')
        
        # 1. 재무제표 조회
        response = dart_client.get_financial_statement(
            corp_code=corp_code,
            bsns_year=bsns_year,
            reprt_code=reprt_code
        )
        
        # 2. 데이터 파싱
        parsed_data = dart_client.parse_financial_data(response)
        
        # 3. 주요 지표 추출
        key_metrics = dart_client.get_key_metrics(parsed_data, fs_type='CFS')
        
        # 4. 재무 비율 계산
        financial_ratios = dart_client.calculate_financial_ratios(parsed_data, fs_type='CFS')
        
        # 5. AI 분석
        report_type = dart_client.get_report_type_name(reprt_code)
        analysis = gemini_analyzer.analyze_financial_data(
            company_name=company_name or corp_code,
            year=bsns_year,
            report_type=report_type,
            key_metrics=key_metrics,
            financial_ratios=financial_ratios
        )
        
        # 6. 결과 반환
        return jsonify({
            'success': True,
            'key_metrics': format_metrics(key_metrics),
            'financial_ratios': financial_ratios,
            'analysis': analysis,
            'company_name': company_name,
            'year': bsns_year,
            'report_type': report_type
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/question', methods=['POST'])
def question():
    """질의응답 API"""
    try:
        data = request.json
        question_text = data.get('question')
        financial_data = data.get('financial_data', {})
        context = data.get('context', '')
        
        answer = gemini_analyzer.answer_question(
            question=question_text,
            financial_data=financial_data,
            context=context
        )
        
        return jsonify({
            'success': True,
            'answer': answer
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


def format_metrics(key_metrics):
    """지표 포맷팅"""
    formatted = {}
    for key, value in key_metrics.items():
        if isinstance(value, dict):
            formatted[key] = {
                'amount': value.get('thstrm_amount', 'N/A'),
                'currency': value.get('currency', 'KRW'),
                'date': value.get('thstrm_dt', '')
            }
    return formatted


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║           📊 OpenDart & Gemini 재무제표 분석 웹 서버 시작                      ║
║                                                                              ║
║                   🌐 http://localhost:5000                                   ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True, host='0.0.0.0', port=5000)


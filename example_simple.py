"""
간단한 사용 예제
"""
from opendart_client import OpenDartClient
from gemini_analyzer import GeminiFinancialAnalyzer

# API 키 설정
OPENDART_API_KEY = "ce1fd4de47dc67bc8060cb6d42b97fb79663aed1"
GEMINI_API_KEY = "AIzaSyCzEaYEDNFoU_TJamkwvbmwKva1v67SeIY"


def simple_example():
    """가장 간단한 사용 예제"""
    
    print("=" * 80)
    print("OpenDart & Gemini 재무제표 분석 - 간단한 예제")
    print("=" * 80)
    
    # 1. 클라이언트 초기화
    print("\n1️⃣ 클라이언트 초기화...")
    dart_client = OpenDartClient(OPENDART_API_KEY)
    gemini_analyzer = GeminiFinancialAnalyzer(GEMINI_API_KEY, model_name='gemini-2.5-flash')
    print("✅ 완료 (Gemini 2.5 Flash 사용)")
    
    # 2. 재무제표 조회
    print("\n2️⃣ 삼성전자 2018년 사업보고서 조회...")
    response = dart_client.get_financial_statement(
        corp_code="00126380",  # 삼성전자
        bsns_year="2018",
        reprt_code="11011"  # 사업보고서
    )
    print(f"✅ {len(response.get('list', []))}개 항목 조회 완료")
    
    # 3. 데이터 파싱
    print("\n3️⃣ 데이터 파싱...")
    parsed_data = dart_client.parse_financial_data(response)
    print("✅ 완료")
    
    # 4. 주요 지표 출력
    print("\n4️⃣ 주요 재무 지표:")
    print("-" * 80)
    key_metrics = dart_client.get_key_metrics(parsed_data, fs_type='CFS')
    
    for metric_name, data in key_metrics.items():
        if isinstance(data, dict):
            amount = data.get('thstrm_amount', 'N/A')
            print(f"  • {metric_name}: {amount} {data.get('currency', 'KRW')}")
    
    # 5. 재무 비율 출력
    print("\n5️⃣ 재무 비율:")
    print("-" * 80)
    financial_ratios = dart_client.calculate_financial_ratios(parsed_data, fs_type='CFS')
    
    for ratio_name, value in financial_ratios.items():
        print(f"  • {ratio_name}: {value}%")
    
    # 6. AI 분석
    print("\n6️⃣ Gemini AI 분석 중...")
    print("-" * 80)
    
    analysis = gemini_analyzer.analyze_financial_data(
        company_name="삼성전자",
        year="2018",
        report_type="사업보고서",
        key_metrics=key_metrics,
        financial_ratios=financial_ratios
    )
    
    print(analysis)
    
    print("\n" + "=" * 80)
    print("분석 완료!")
    print("=" * 80)


if __name__ == "__main__":
    simple_example()


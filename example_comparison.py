"""
기간별 비교 분석 예제
"""
from opendart_client import OpenDartClient
from gemini_analyzer import GeminiFinancialAnalyzer

# API 키 설정
OPENDART_API_KEY = "ce1fd4de47dc67bc8060cb6d42b97fb79663aed1"
GEMINI_API_KEY = "AIzaSyCzEaYEDNFoU_TJamkwvbmwKva1v67SeIY"


def compare_years(corp_code: str, company_name: str, year1: str, year2: str):
    """
    두 연도의 재무제표 비교 분석
    
    Args:
        corp_code: 기업 고유번호
        company_name: 기업명
        year1: 첫 번째 연도
        year2: 두 번째 연도
    """
    
    print("=" * 80)
    print(f"{company_name} {year1}년 vs {year2}년 비교 분석")
    print("=" * 80)
    
    # 클라이언트 초기화
    dart_client = OpenDartClient(OPENDART_API_KEY)
    gemini_analyzer = GeminiFinancialAnalyzer(GEMINI_API_KEY, model_name='gemini-2.5-flash')
    
    # 첫 번째 연도 데이터 조회
    print(f"\n📥 {year1}년 데이터 조회 중...")
    response1 = dart_client.get_financial_statement(
        corp_code=corp_code,
        bsns_year=year1,
        reprt_code="11011"  # 사업보고서
    )
    parsed_data1 = dart_client.parse_financial_data(response1)
    key_metrics1 = dart_client.get_key_metrics(parsed_data1, fs_type='CFS')
    ratios1 = dart_client.calculate_financial_ratios(parsed_data1, fs_type='CFS')
    print("✅ 완료")
    
    # 두 번째 연도 데이터 조회
    print(f"\n📥 {year2}년 데이터 조회 중...")
    response2 = dart_client.get_financial_statement(
        corp_code=corp_code,
        bsns_year=year2,
        reprt_code="11011"
    )
    parsed_data2 = dart_client.parse_financial_data(response2)
    key_metrics2 = dart_client.get_key_metrics(parsed_data2, fs_type='CFS')
    ratios2 = dart_client.calculate_financial_ratios(parsed_data2, fs_type='CFS')
    print("✅ 완료")
    
    # 비교 출력
    print(f"\n📊 주요 지표 비교")
    print("=" * 80)
    print(f"{'지표':<20} {year1:>20} {year2:>20} {'증감율':>15}")
    print("-" * 80)
    
    for metric_name in key_metrics1.keys():
        if metric_name in key_metrics2:
            val1_str = key_metrics1[metric_name].get('thstrm_amount', '0')
            val2_str = key_metrics2[metric_name].get('thstrm_amount', '0')
            
            val1 = dart_client.format_amount(val1_str)
            val2 = dart_client.format_amount(val2_str)
            
            if val1 and val2 and val1 != 0:
                change_rate = ((val2 - val1) / val1) * 100
                print(f"{metric_name:<20} {val1_str:>20} {val2_str:>20} {change_rate:>14.2f}%")
    
    print("\n📈 재무 비율 비교")
    print("=" * 80)
    print(f"{'비율':<20} {year1:>20} {year2:>20} {'증감':>15}")
    print("-" * 80)
    
    for ratio_name in ratios1.keys():
        if ratio_name in ratios2:
            val1 = ratios1[ratio_name]
            val2 = ratios2[ratio_name]
            change = val2 - val1
            print(f"{ratio_name:<20} {val1:>19.2f}% {val2:>19.2f}% {change:>14.2f}%p")
    
    # AI 비교 분석
    print(f"\n🤖 Gemini AI 비교 분석")
    print("=" * 80)
    print("분석 중...")
    
    comparison_data = {
        year1: {
            'key_metrics': key_metrics1,
            'financial_ratios': ratios1
        },
        year2: {
            'key_metrics': key_metrics2,
            'financial_ratios': ratios2
        }
    }
    
    analysis = gemini_analyzer.compare_periods(
        company_name=company_name,
        current_data=comparison_data[year2],
        previous_data=comparison_data[year1]
    )
    
    print(analysis)
    
    print("\n" + "=" * 80)
    print("비교 분석 완료!")
    print("=" * 80)


def example_samsung_comparison():
    """삼성전자 2017년 vs 2018년 비교"""
    compare_years(
        corp_code="00126380",
        company_name="삼성전자",
        year1="2017",
        year2="2018"
    )


if __name__ == "__main__":
    example_samsung_comparison()


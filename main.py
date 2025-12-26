"""
OpenDart API와 Gemini API를 활용한 재무제표 분석 메인 스크립트
"""
from opendart_client import OpenDartClient
from gemini_analyzer import GeminiFinancialAnalyzer
import json
from typing import Dict


# API 키 설정
OPENDART_API_KEY = "ce1fd4de47dc67bc8060cb6d42b97fb79663aed1"
GEMINI_API_KEY = "AIzaSyCzEaYEDNFoU_TJamkwvbmwKva1v67SeIY"


def print_separator(title: str = ""):
    """구분선 출력"""
    if title:
        print(f"\n{'='*80}")
        print(f" {title}")
        print(f"{'='*80}\n")
    else:
        print(f"{'='*80}\n")


def print_financial_data(parsed_data: Dict, fs_type: str = 'CFS'):
    """재무 데이터 출력"""
    fs_name = "연결재무제표" if fs_type == 'CFS' else "재무제표"
    print_separator(f"{fs_name}")
    
    # 재무상태표
    bs = parsed_data.get(fs_type, {}).get('BS', {})
    if bs:
        print("📊 재무상태표 (Balance Sheet)")
        print("-" * 80)
        for account_name, data in bs.items():
            print(f"\n[{account_name}]")
            print(f"  당기({data.get('thstrm_nm')}): {data.get('thstrm_amount')} {data.get('currency')}")
            print(f"  전기({data.get('frmtrm_nm')}): {data.get('frmtrm_amount')} {data.get('currency')}")
            if data.get('bfefrmtrm_amount'):
                print(f"  전전기({data.get('bfefrmtrm_nm')}): {data.get('bfefrmtrm_amount')} {data.get('currency')}")
    
    # 손익계산서
    is_data = parsed_data.get(fs_type, {}).get('IS', {})
    if is_data:
        print("\n" + "="*80)
        print("💰 손익계산서 (Income Statement)")
        print("-" * 80)
        for account_name, data in is_data.items():
            print(f"\n[{account_name}]")
            print(f"  당기({data.get('thstrm_nm')}): {data.get('thstrm_amount')} {data.get('currency')}")
            print(f"  전기({data.get('frmtrm_nm')}): {data.get('frmtrm_amount')} {data.get('currency')}")
            if data.get('bfefrmtrm_amount'):
                print(f"  전전기({data.get('bfefrmtrm_nm')}): {data.get('bfefrmtrm_amount')} {data.get('currency')}")


def print_financial_ratios(ratios: Dict):
    """재무 비율 출력"""
    print_separator("📈 재무 비율 분석")
    
    if not ratios:
        print("계산 가능한 재무 비율이 없습니다.")
        return
    
    for ratio_name, value in ratios.items():
        print(f"{ratio_name}: {value}%")


def example_samsung_2018():
    """예제: 삼성전자 2018년 사업보고서 분석"""
    print_separator("🏢 삼성전자 2018년 사업보고서 분석")
    
    # 클라이언트 초기화
    dart_client = OpenDartClient(OPENDART_API_KEY)
    gemini_analyzer = GeminiFinancialAnalyzer(GEMINI_API_KEY, model_name='gemini-2.5-flash')
    
    # 1. OpenDart API로 재무제표 조회
    print("📥 OpenDart API에서 재무제표 데이터 조회 중...")
    try:
        response = dart_client.get_financial_statement(
            corp_code="00126380",  # 삼성전자
            bsns_year="2018",
            reprt_code="11011"  # 사업보고서
        )
        print(f"✅ 데이터 조회 성공! (총 {len(response.get('list', []))}개 항목)")
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        return
    
    # 2. 데이터 파싱
    print("\n🔄 데이터 파싱 중...")
    parsed_data = dart_client.parse_financial_data(response)
    
    # 3. 연결재무제표 출력
    print_financial_data(parsed_data, fs_type='CFS')
    
    # 4. 주요 지표 추출
    print_separator("📊 주요 재무 지표")
    key_metrics = dart_client.get_key_metrics(parsed_data, fs_type='CFS')
    for metric_name, data in key_metrics.items():
        if isinstance(data, dict):
            print(f"{metric_name}: {data.get('thstrm_amount')} {data.get('currency')}")
    
    # 5. 재무 비율 계산
    financial_ratios = dart_client.calculate_financial_ratios(parsed_data, fs_type='CFS')
    print_financial_ratios(financial_ratios)
    
    # 6. Gemini AI 분석
    print_separator("🤖 Gemini AI 재무 분석")
    print("분석 중... (약 10-20초 소요)")
    
    analysis = gemini_analyzer.analyze_financial_data(
        company_name="삼성전자",
        year="2018",
        report_type="사업보고서",
        key_metrics=key_metrics,
        financial_ratios=financial_ratios
    )
    
    print(analysis)
    
    # 7. 요약 생성
    print_separator("📝 재무제표 요약")
    print("요약 생성 중...")
    
    summary = gemini_analyzer.generate_summary(
        company_name="삼성전자",
        parsed_data=parsed_data,
        fs_type='CFS'
    )
    
    print(summary)


def custom_analysis(corp_code: str, bsns_year: str, reprt_code: str, company_name: str = ""):
    """사용자 정의 분석"""
    print_separator(f"🏢 {company_name or corp_code} {bsns_year}년 재무제표 분석")
    
    # 클라이언트 초기화
    dart_client = OpenDartClient(OPENDART_API_KEY)
    gemini_analyzer = GeminiFinancialAnalyzer(GEMINI_API_KEY, model_name='gemini-2.5-flash')
    
    # 보고서 유형 확인
    report_type = dart_client.get_report_type_name(reprt_code)
    print(f"보고서 유형: {report_type}")
    
    # 1. 재무제표 조회
    print("\n📥 재무제표 데이터 조회 중...")
    try:
        response = dart_client.get_financial_statement(
            corp_code=corp_code,
            bsns_year=bsns_year,
            reprt_code=reprt_code
        )
        print(f"✅ 데이터 조회 성공! (총 {len(response.get('list', []))}개 항목)")
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        return None
    
    # 2. 데이터 파싱
    parsed_data = dart_client.parse_financial_data(response)
    
    # 3. 주요 지표 및 비율 계산
    key_metrics_cfs = dart_client.get_key_metrics(parsed_data, fs_type='CFS')
    financial_ratios_cfs = dart_client.calculate_financial_ratios(parsed_data, fs_type='CFS')
    
    # 4. 결과 출력
    print_financial_data(parsed_data, fs_type='CFS')
    print_financial_ratios(financial_ratios_cfs)
    
    # 5. AI 분석
    print_separator("🤖 Gemini AI 재무 분석")
    print("분석 중...")
    
    analysis = gemini_analyzer.analyze_financial_data(
        company_name=company_name or corp_code,
        year=bsns_year,
        report_type=report_type,
        key_metrics=key_metrics_cfs,
        financial_ratios=financial_ratios_cfs
    )
    
    print(analysis)
    
    return {
        'parsed_data': parsed_data,
        'key_metrics': key_metrics_cfs,
        'financial_ratios': financial_ratios_cfs,
        'analysis': analysis
    }


def interactive_qa(financial_data: Dict, company_name: str = ""):
    """대화형 질의응답"""
    gemini_analyzer = GeminiFinancialAnalyzer(GEMINI_API_KEY, model_name='gemini-2.0-flash-exp')
    
    print_separator("💬 대화형 재무 분석 Q&A")
    print("재무 데이터에 대해 질문해보세요. (종료하려면 'quit' 또는 'exit' 입력)")
    print("-" * 80)
    
    while True:
        question = input("\n질문: ").strip()
        
        if question.lower() in ['quit', 'exit', '종료', '나가기']:
            print("Q&A를 종료합니다.")
            break
        
        if not question:
            continue
        
        print("\n답변 생성 중...")
        answer = gemini_analyzer.answer_question(
            question=question,
            financial_data=financial_data,
            context=f"회사명: {company_name}" if company_name else ""
        )
        
        print(f"\n답변:\n{answer}")
        print("-" * 80)


def save_analysis_report(result: Dict, filename: str = "financial_report.json"):
    """분석 결과를 JSON 파일로 저장"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 분석 결과가 '{filename}' 파일로 저장되었습니다.")
    except Exception as e:
        print(f"\n❌ 파일 저장 중 오류 발생: {e}")


def main():
    """메인 함수"""
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║                   📊 OpenDart & Gemini 재무제표 분석 시스템                    ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """)
    
    while True:
        print("\n메뉴를 선택하세요:")
        print("1. 삼성전자 2018년 사업보고서 분석 (예제)")
        print("2. 사용자 정의 분석")
        print("3. 대화형 Q&A (이전 분석 결과 필요)")
        print("4. 종료")
        
        choice = input("\n선택 (1-4): ").strip()
        
        if choice == '1':
            example_samsung_2018()
            
        elif choice == '2':
            print("\n" + "="*80)
            corp_code = input("고유번호 (8자리): ").strip()
            bsns_year = input("사업연도 (4자리, 예: 2018): ").strip()
            
            print("\n보고서 코드:")
            print("  11013: 1분기보고서")
            print("  11012: 반기보고서")
            print("  11014: 3분기보고서")
            print("  11011: 사업보고서")
            reprt_code = input("보고서 코드: ").strip()
            
            company_name = input("회사명 (선택사항): ").strip()
            
            result = custom_analysis(corp_code, bsns_year, reprt_code, company_name)
            
            if result:
                save_option = input("\n분석 결과를 파일로 저장하시겠습니까? (y/n): ").strip().lower()
                if save_option == 'y':
                    filename = input("파일명 (기본값: financial_report.json): ").strip()
                    if not filename:
                        filename = "financial_report.json"
                    save_analysis_report(result, filename)
                
                qa_option = input("\n대화형 Q&A를 시작하시겠습니까? (y/n): ").strip().lower()
                if qa_option == 'y':
                    interactive_qa(result['parsed_data'], company_name)
        
        elif choice == '3':
            print("\n먼저 '사용자 정의 분석'을 실행해주세요.")
        
        elif choice == '4':
            print("\n프로그램을 종료합니다. 감사합니다!")
            break
        
        else:
            print("\n❌ 잘못된 선택입니다. 1-4 사이의 숫자를 입력해주세요.")


if __name__ == "__main__":
    main()


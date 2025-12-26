"""
OpenDart에서 전체 기업 목록 가져오기
"""
import requests
import zipfile
import io
import xml.etree.ElementTree as ET
import json

OPENDART_API_KEY = "ce1fd4de47dc67bc8060cb6d42b97fb79663aed1"

def get_all_companies():
    """전체 기업 목록 다운로드"""
    print("OpenDart에서 전체 기업 목록 다운로드 중...")
    
    url = "https://opendart.fss.or.kr/api/corpCode.xml"
    params = {'crtfc_key': OPENDART_API_KEY}
    
    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        
        # ZIP 파일 압축 해제
        with zipfile.ZipFile(io.BytesIO(response.content)) as z:
            with z.open('CORPCODE.xml') as f:
                tree = ET.parse(f)
                root = tree.getroot()
                
                companies = {}
                stock_companies = []
                
                for corp in root.findall('list'):
                    corp_name = corp.find('corp_name').text
                    corp_code = corp.find('corp_code').text
                    stock_code = corp.find('stock_code')
                    
                    # 상장회사만 (종목코드가 있는 회사)
                    if stock_code is not None and stock_code.text and stock_code.text.strip():
                        companies[corp_name] = {
                            'corp_code': corp_code,
                            'stock_code': stock_code.text.strip()
                        }
                        stock_companies.append({
                            'name': corp_name,
                            'corp_code': corp_code,
                            'stock_code': stock_code.text.strip()
                        })
                
                print(f"총 {len(stock_companies)}개 상장기업 발견")
                
                # JSON 파일로 저장
                with open('companies.json', 'w', encoding='utf-8') as f:
                    json.dump(stock_companies, f, ensure_ascii=False, indent=2)
                
                print("companies.json 파일로 저장 완료")
                
                # 주요 기업 출력
                print("\n주요 기업 샘플:")
                for i, company in enumerate(sorted(stock_companies, key=lambda x: x['name'])[:20]):
                    print(f"  {i+1}. {company['name']} ({company['stock_code']}) - {company['corp_code']}")
                
                return stock_companies
                
    except Exception as e:
        print(f"오류 발생: {e}")
        return []


if __name__ == "__main__":
    companies = get_all_companies()
    print(f"\n완료! 총 {len(companies)}개 기업 데이터 준비됨")


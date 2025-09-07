"""
검색 서비스 테스트 스크립트
"""

from search_service import SearchService
from sample_data import get_sample_documents
import time

def test_search_service():
    """검색 서비스 테스트"""
    print("=== Milvus 벡터 검색 서비스 테스트 ===\n")
    
    try:
        # 검색 서비스 초기화
        print("1. 검색 서비스 초기화 중...")
        search_service = SearchService()
        print("===== 검색 서비스 초기화 완료\n")
        
        # 컬렉션 정보 확인
        print("2. 컬렉션 정보 확인...")
        info = search_service.get_collection_info()
        print(f"   컬렉션명: {info['name']}")
        print(f"   문서 수: {info['num_entities']}개\n")
        
        # 샘플 문서 추가
        print("3. 샘플 문서 추가 중...")
        sample_docs = get_sample_documents()
        success = search_service.add_documents(sample_docs)
        
        if success:
            print(f"===== {len(sample_docs)}개 샘플 문서 추가 완료\n")
        else:
            print("===== 샘플 문서 추가 실패\n")
            return
        
        # 컬렉션 정보 재확인
        print("4. 업데이트된 컬렉션 정보...")
        info = search_service.get_collection_info()
        print(f"   문서 수: {info['num_entities']}개\n")
        
        # 검색 테스트
        test_queries = [
            "인공지능이란 무엇인가?",
            "벡터 데이터베이스의 특징",
            "Milvus의 장점",
            "LangChain 프레임워크",
            "자연어 처리 기술",
            "임베딩의 개념",
            "Flask 웹 프레임워크",
            "머신러닝 방법론",
            "데이터베이스 종류"
        ]
        
        print("5. 검색 테스트 수행...")
        for i, query in enumerate(test_queries, 1):
            print(f"\n--- 검색 테스트 {i} ---")
            print(f"쿼리: {query}")
            
            start_time = time.time()
            results = search_service.search(query, top_k=3)
            end_time = time.time()
            
            print(f"검색 시간: {(end_time - start_time)*1000:.2f}ms")
            print(f"결과 수: {len(results)}개")
            
            for j, result in enumerate(results, 1):
                print(f"  {j}. 유사도: {result['score']:.4f}")
                print(f"     내용: {result['text'][:100]}...")
                print()
        
        print("===== 모든 테스트 완료!")
        
    except Exception as e:
        print(f"===== 테스트 중 오류 발생: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_search_service()

from milvus_client import MilvusClient
from embedding_service import EmbeddingService
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SearchService:
    def __init__(self):
        """검색 서비스 초기화"""
        self.milvus_client = MilvusClient()
        self.embedding_service = EmbeddingService()
        logger.info("검색 서비스 초기화 완료")
    
    def add_documents(self, documents):
        """
        문서를 벡터 DB에 추가
        
        Args:
            documents: 추가할 문서 리스트
            
        Returns:
            bool: 성공 여부
        """
        try:
            logger.info(f"{len(documents)}개 문서 처리 시작")
            
            # 문서 임베딩
            text_chunks, embeddings = self.embedding_service.embed_documents(documents)
            
            # Milvus에 삽입
            if hasattr(embeddings, 'tolist'):
                embeddings_list = embeddings.tolist()
            else:
                embeddings_list = embeddings
            self.milvus_client.insert_documents(text_chunks, embeddings_list)
            
            logger.info("문서 추가 완료")
            return True
        except Exception as e:
            logger.error(f"문서 추가 실패: {e}")
            return False
    
    def search(self, query, top_k=5):
        """
        쿼리로 문서 검색
        
        Args:
            query: 검색 쿼리
            top_k: 반환할 결과 수
            
        Returns:
            list: 검색 결과 리스트
        """
        try:
            logger.info(f"검색 쿼리: {query}")
            
            # 쿼리 임베딩
            query_vector = self.embedding_service.embed_text(query)
            
            # 벡터 검색
            search_results = self.milvus_client.search(query_vector, top_k)
            
            # 결과 포맷팅
            results = []
            for hit in search_results:
                result = {
                    "text": hit.entity.get("text"),
                    "score": float(hit.score),
                    "distance": float(hit.distance)
                }
                results.append(result)
            
            logger.info(f"{len(results)}개 검색 결과 반환")
            return results
        except Exception as e:
            logger.error(f"검색 실패: {e}")
            return []
    
    def get_collection_info(self):
        """컬렉션 정보 반환"""
        return self.milvus_client.get_collection_info()
    
    def get_collection_data(self, limit=100):
        """컬렉션 데이터 조회"""
        return self.milvus_client.get_collection_data(limit)
    
    def get_collection_stats(self):
        """컬렉션 상세 통계 조회"""
        return self.milvus_client.get_collection_stats()
    
    def clear_collection(self):
        """컬렉션 데이터 삭제"""
        try:
            collection_name = self.milvus_client.config.COLLECTION_NAME
            if self.milvus_client.collection:
                self.milvus_client.collection.drop()
                logger.info(f"컬렉션 '{collection_name}' 삭제 완료")
                # 컬렉션 재생성
                self.milvus_client.setup_collection()
                return True
        except Exception as e:
            logger.error(f"컬렉션 삭제 실패: {e}")
            return False

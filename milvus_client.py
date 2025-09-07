from pymilvus import connections, Collection, CollectionSchema, FieldSchema, DataType, utility
from config import Config
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MilvusClient:
    def __init__(self):
        self.config = Config()
        self.collection = None
        self.connect()
        self.setup_collection()
    
    def connect(self):
        """Milvus 서버에 연결"""
        try:
            # WSL 컨테이너의 Milvus 서버 우선 연결
            connections.connect(
                alias="default",
                host=self.config.MILVUS_HOST,
                port=self.config.MILVUS_PORT
            )
            logger.info(f"WSL 컨테이너의 Milvus 서버에 연결됨: {self.config.MILVUS_HOST}:{self.config.MILVUS_PORT}")
        except Exception as e:
            logger.error(f"WSL 컨테이너 Milvus 연결 실패: {e}")
            # Milvus Lite로 폴백 시도
            try:
                connections.connect(
                    alias="default",
                    uri="milvus_lite.db"
                )
                logger.info("Milvus Lite에 연결됨 (로컬 파일: milvus_lite.db)")
            except Exception as e2:
                logger.error(f"Milvus Lite 연결도 실패: {e2}")
                raise
    
    def setup_collection(self):
        """컬렉션 스키마 설정 및 생성"""
        collection_name = self.config.COLLECTION_NAME
        
        # 기존 컬렉션이 있는지 확인
        if utility.has_collection(collection_name):
            logger.info(f"기존 컬렉션 '{collection_name}' 로드 중...")
            self.collection = Collection(collection_name)
        else:
            logger.info(f"새 컬렉션 '{collection_name}' 생성 중...")
            
            # 필드 스키마 정의
            fields = [
                FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
                FieldSchema(name="text", dtype=DataType.VARCHAR, max_length=65535),
                FieldSchema(name="vector", dtype=DataType.FLOAT_VECTOR, dim=self.config.VECTOR_DIMENSION)
            ]
            
            # 컬렉션 스키마 생성
            schema = CollectionSchema(fields, f"{collection_name} collection")
            
            # 컬렉션 생성
            self.collection = Collection(collection_name, schema)
            
            # 인덱스 생성
            index_params = {
                "metric_type": "L2",
                "index_type": "IVF_FLAT",
                "params": {"nlist": 128}
            }
            self.collection.create_index("vector", index_params)
            logger.info("인덱스 생성 완료")
    
    def insert_documents(self, texts, vectors):
        """문서와 벡터를 컬렉션에 삽입"""
        try:
            data = [texts, vectors]
            self.collection.insert(data)
            self.collection.flush()
            logger.info(f"{len(texts)}개 문서 삽입 완료")
        except Exception as e:
            logger.error(f"문서 삽입 실패: {e}")
            raise
    
    def search(self, query_vector, top_k=5):
        """벡터 검색 수행"""
        try:
            self.collection.load()
            
            search_params = {
                "metric_type": "L2",
                "params": {"nprobe": 10}
            }
            
            results = self.collection.search(
                data=[query_vector],
                anns_field="vector",
                param=search_params,
                limit=top_k,
                output_fields=["text"]
            )
            
            return results[0]
        except Exception as e:
            logger.error(f"검색 실패: {e}")
            raise
    
    def get_collection_info(self):
        """컬렉션 정보 반환"""
        if self.collection:
            return {
                "name": self.collection.name,
                "num_entities": self.collection.num_entities,
                "schema": str(self.collection.schema)
            }
        return None

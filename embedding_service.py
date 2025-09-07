from sentence_transformers import SentenceTransformer
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EmbeddingService:
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        """
        임베딩 서비스 초기화
        
        Args:
            model_name: 사용할 임베딩 모델명
        """
        self.model_name = model_name
        self.model = None
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
        )
        self.load_model()
    
    def load_model(self):
        """임베딩 모델 로드"""
        try:
            logger.info(f"임베딩 모델 로드 중: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
            logger.info("임베딩 모델 로드 완료")
        except Exception as e:
            logger.error(f"모델 로드 실패: {e}")
            raise
    
    def split_text(self, text):
        """
        텍스트를 청크로 분할
        
        Args:
            text: 분할할 텍스트
            
        Returns:
            list: 분할된 텍스트 청크 리스트
        """
        try:
            # LangChain Document 객체로 변환
            doc = Document(page_content=text)
            
            # 텍스트 분할
            chunks = self.text_splitter.split_documents([doc])
            
            # 텍스트만 추출
            text_chunks = [chunk.page_content for chunk in chunks]
            
            logger.info(f"텍스트를 {len(text_chunks)}개 청크로 분할")
            return text_chunks
        except Exception as e:
            logger.error(f"텍스트 분할 실패: {e}")
            raise
    
    def embed_text(self, text):
        """
        텍스트를 벡터로 임베딩
        
        Args:
            text: 임베딩할 텍스트
            
        Returns:
            numpy.ndarray: 임베딩 벡터
        """
        try:
            if isinstance(text, list):
                # 여러 텍스트를 한번에 임베딩
                embeddings = self.model.encode(text)
            else:
                # 단일 텍스트 임베딩
                embeddings = self.model.encode([text])
                embeddings = embeddings[0]
            
            return embeddings
        except Exception as e:
            logger.error(f"텍스트 임베딩 실패: {e}")
            raise
    
    def embed_documents(self, documents):
        """
        여러 문서를 임베딩
        
        Args:
            documents: 임베딩할 문서 리스트
            
        Returns:
            tuple: (텍스트 청크 리스트, 임베딩 벡터 리스트)
        """
        try:
            all_chunks = []
            all_embeddings = []
            
            for doc in documents:
                # 텍스트 분할
                chunks = self.split_text(doc)
                all_chunks.extend(chunks)
                
                # 임베딩 생성
                embeddings = self.embed_text(chunks)
                all_embeddings.extend(embeddings)
            
            logger.info(f"총 {len(all_chunks)}개 청크 임베딩 완료")
            return all_chunks, all_embeddings
        except Exception as e:
            logger.error(f"문서 임베딩 실패: {e}")
            raise
    
    def get_embedding_dimension(self):
        """임베딩 벡터 차원 반환"""
        if self.model:
            # 테스트 텍스트로 차원 확인
            test_embedding = self.embed_text("test")
            return len(test_embedding)
        return None

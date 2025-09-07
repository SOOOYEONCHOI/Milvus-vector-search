import os
import socket
from dotenv import load_dotenv

load_dotenv()

def get_wsl_ip():
    """WSL IP 주소를 동적으로 가져오기"""
    try:
        # WSL에서 실행 중인지 확인
        if os.path.exists('/proc/version'):
            with open('/proc/version', 'r') as f:
                if 'microsoft' in f.read().lower():
                    # WSL에서 실행 중 - localhost 사용
                    return 'localhost'
        
        # Windows에서 실행 중인 경우 WSL IP 확인
        # WSL2의 기본 게이트웨이 IP 사용
        import subprocess
        result = subprocess.run(['wsl', 'hostname', '-I'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            return result.stdout.strip().split()[0]
    except:
        pass
    
    # 폴백: localhost 사용
    return 'localhost'

class Config:
    # Milvus 설정
    # WSL 컨테이너의 Milvus 서버 연결
    MILVUS_HOST = os.getenv('MILVUS_HOST', get_wsl_ip())
    MILVUS_PORT = os.getenv('MILVUS_PORT', '19530')
    
    # OpenAI 설정 (선택사항)
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    
    # Flask 설정
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    FLASK_DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # 벡터 차원 (sentence-transformers/all-MiniLM-L6-v2 모델 기준)
    VECTOR_DIMENSION = 384
    
    # 컬렉션 이름
    COLLECTION_NAME = 'document_search'

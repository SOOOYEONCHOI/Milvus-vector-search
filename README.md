# ===== Milvus 벡터 검색 서비스

Milvus 벡터 데이터베이스와 LangChain을 활용한 지능형 문서 검색 서비스입니다.

## ===== 주요 기능

- **벡터 검색**: 의미적 유사성을 기반으로 한 고성능 문서 검색
- **문서 임베딩**: LangChain과 Sentence Transformers를 활용한 자동 문서 임베딩
- **웹 인터페이스**: 사용자 친화적인 Flask 웹 애플리케이션
- **RESTful API**: 프로그래밍 방식으로 접근 가능한 API
- **실시간 검색**: 빠른 응답 시간의 실시간 검색 기능
- **WSL 지원**: Windows WSL2 환경에서 완벽 동작
- **Docker Compose**: 원클릭 Milvus 서버 배포

## ===== 아키텍처

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Flask Web     │    │  Search Service │    │   Milvus DB     │
│   Application   │◄──►│                 │◄──►│   (WSL Docker)  │
│   (Port 5003)   │    └─────────────────┘    └─────────────────┘
└─────────────────┘              │                    │
                                 ▼                    ▼
                    ┌─────────────────┐    ┌─────────────────┐
                    │ Embedding       │    │   Attu UI       │
                    │ Service         │    │ (Port 3000)     │
                    └─────────────────┘    └─────────────────┘
```

## ===== 빠른 시작

### 1. 사전 요구사항

- **Python 3.8+**
- **Docker & Docker Compose**
- **WSL2** (Windows 사용자)

### 2. Milvus 서버 실행 (WSL)

```bash
# WSL에서 Docker Compose로 Milvus 실행
wsl docker-compose up -d

# 서비스 상태 확인
wsl docker-compose ps

# 로그 확인
wsl docker-compose logs -f milvus
```

**실행되는 서비스들:**
- **Milvus**: 벡터 데이터베이스 (포트 19530, 9091)
- **etcd**: 메타데이터 저장소
- **MinIO**: 객체 스토리지 (포트 9000, 9001)
- **Attu**: Milvus 관리 UI (포트 3000)

### 3. 프로젝트 설정

```bash
# 저장소 클론
git clone <repository-url>
cd Milvus-vector-search

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

### 4. 애플리케이션 실행

```bash
# 웹 서버 실행
python app.py
```

**접속 URL:**
- **웹 애플리케이션**: http://localhost:5003
- **Attu UI**: http://localhost:3000
- **MinIO Console**: http://localhost:9001 (ID: minioadmin, PW: minioadmin)

## ===== 테스트

### 샘플 데이터로 테스트

```bash
# 검색 서비스 테스트 실행
python test_search.py
```

### 샘플 문서 확인

```bash
# 샘플 문서 목록 출력
python sample_data.py
```

## ===== API 사용법

### 1. 문서 검색

```bash
curl -X POST http://localhost:5003/api/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "인공지능이란 무엇인가?",
    "top_k": 5
  }'
```

### 2. 문서 추가

```bash
curl -X POST http://localhost:5003/api/documents \
  -H "Content-Type: application/json" \
  -d '{
    "documents": [
      "추가할 문서 내용 1",
      "추가할 문서 내용 2"
    ]
  }'
```

### 3. 컬렉션 정보 조회

```bash
curl http://localhost:5003/api/collection/info
```

### 4. 컬렉션 삭제

```bash
curl -X DELETE http://localhost:5003/api/collection/clear
```

### 5. 헬스 체크

```bash
curl http://localhost:5003/api/health
```

## ===== 설정 옵션

### config.py 주요 설정

- `MILVUS_HOST`: Milvus 서버 호스트 (기본값: WSL IP 자동 감지)
- `MILVUS_PORT`: Milvus 서버 포트 (기본값: 19530)
- `VECTOR_DIMENSION`: 벡터 차원 (기본값: 384)
- `COLLECTION_NAME`: 컬렉션 이름 (기본값: document_search)

### WSL IP 자동 감지

프로젝트는 자동으로 WSL IP를 감지합니다:
- **Windows에서 실행 시**: WSL IP 자동 감지
- **WSL에서 실행 시**: localhost 사용
- **수동 설정**: `MILVUS_HOST` 환경변수로 지정 가능

### 임베딩 모델 변경

`embedding_service.py`에서 다른 임베딩 모델을 사용할 수 있습니다:

```python
# 예: OpenAI 임베딩 모델 사용
embedding_service = EmbeddingService("text-embedding-ada-002")
```

## ===== 프로젝트 구조

```
Milvus-vector-search/
├── app.py                 # Flask 웹 애플리케이션 (포트 5003)
├── config.py              # 설정 파일 (WSL IP 자동 감지)
├── milvus_client.py       # Milvus 클라이언트
├── embedding_service.py   # 임베딩 서비스
├── search_service.py      # 검색 서비스
├── sample_data.py         # 샘플 데이터
├── test_search.py         # 테스트 스크립트
├── requirements.txt       # Python 의존성
├── docker-compose.yml     # Milvus 서버 구성
├── templates/
│   └── index.html         # 웹 인터페이스
└── README.md              # 프로젝트 문서
```

## ===== 기술 스택

- **백엔드**: Python 3.8+, Flask 3.0.0
- **벡터 데이터베이스**: Milvus 2.4.0 (WSL Docker)
- **임베딩**: Sentence Transformers, LangChain 0.1.0
- **프론트엔드**: HTML5, CSS3, JavaScript (ES6+)
- **컨테이너**: Docker, Docker Compose
- **인프라**: WSL2, MinIO, etcd
- **관리 UI**: Attu 2.3.4

## ===== 주요 컴포넌트

### MilvusClient
- Milvus 서버 연결 및 관리
- 컬렉션 생성 및 인덱싱
- 벡터 데이터 삽입 및 검색

### EmbeddingService
- 텍스트 임베딩 생성 (sentence-transformers/all-MiniLM-L6-v2)
- 문서 청킹 (LangChain 활용)
- 다양한 임베딩 모델 지원

### SearchService
- 통합 검색 인터페이스
- 문서 추가 및 검색 기능
- 컬렉션 관리

## ===== 문제 해결

### Milvus 연결 오류

#### WSL 컨테이너 사용 시
```bash
# Docker Compose 서비스 상태 확인
wsl docker-compose ps

# Milvus 로그 확인
wsl docker-compose logs milvus

# WSL IP 확인 (Windows에서 실행 시)
wsl hostname -I

# 모든 서비스 재시작
wsl docker-compose down && wsl docker-compose up -d
```

#### Docker credential 오류 해결
```bash
# WSL에서 Docker credential 설정
wsl rm -f ~/.docker/config.json
wsl docker system prune -f
```

### WSL IP 연결 문제
```bash
# WSL IP 수동 확인
wsl hostname -I

# Windows에서 WSL IP로 직접 연결 테스트
telnet <WSL_IP> 19530

# 환경변수로 IP 강제 설정
export MILVUS_HOST=<WSL_IP>
```

### 웹 UI 접속 문제
- **Attu UI**: http://localhost:3000 (Milvus 관리)
- **MinIO Console**: http://localhost:9001 (객체 스토리지)
- **Flask App**: http://localhost:5003 (검색 서비스)

### 메모리 부족 오류
- Milvus 서버의 메모리 설정을 늘리거나
- 문서 청크 크기를 줄여보세요

### 임베딩 모델 로드 오류
- 인터넷 연결을 확인하고
- 모델 다운로드가 완료될 때까지 기다려보세요

## ===== 성능 최적화

1. **인덱스 튜닝**: Milvus 인덱스 파라미터 조정
2. **배치 처리**: 여러 문서를 한 번에 처리
3. **캐싱**: 자주 사용되는 임베딩 결과 캐싱
4. **청크 크기**: 문서 청크 크기 최적화

## ===== 버전 정보

- **Milvus**: 2.4.0
- **Attu**: 2.3.4
- **Python**: 3.8+
- **Flask**: 3.0.0
- **LangChain**: 0.1.0
- **Sentence Transformers**: 2.7.0+

## ===== 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## ===== 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## ===== 지원

문제가 발생하거나 질문이 있으시면 이슈를 생성해 주세요.

---

**Made with ===== using Milvus and LangChain**
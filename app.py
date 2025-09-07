from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from search_service import SearchService
import logging

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# 검색 서비스 초기화
search_service = SearchService()

@app.route('/')
def index():
    """메인 페이지"""
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])
def search():
    """검색 API"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        top_k = data.get('top_k', 5)
        
        if not query:
            return jsonify({'error': '검색 쿼리가 필요합니다.'}), 400
        
        # 검색 수행
        results = search_service.search(query, top_k)
        
        return jsonify({
            'query': query,
            'results': results,
            'total': len(results)
        })
    
    except Exception as e:
        logger.error(f"검색 API 오류: {e}")
        return jsonify({'error': '검색 중 오류가 발생했습니다.'}), 500

@app.route('/api/documents', methods=['POST'])
def add_documents():
    """문서 추가 API"""
    try:
        data = request.get_json()
        documents = data.get('documents', [])
        
        if not documents:
            return jsonify({'error': '추가할 문서가 필요합니다.'}), 400
        
        # 문서 추가
        success = search_service.add_documents(documents)
        
        if success:
            return jsonify({'message': f'{len(documents)}개 문서가 성공적으로 추가되었습니다.'})
        else:
            return jsonify({'error': '문서 추가에 실패했습니다.'}), 500
    
    except Exception as e:
        logger.error(f"문서 추가 API 오류: {e}")
        return jsonify({'error': '문서 추가 중 오류가 발생했습니다.'}), 500

@app.route('/api/collection/info', methods=['GET'])
def get_collection_info():
    """컬렉션 정보 조회 API"""
    try:
        info = search_service.get_collection_info()
        return jsonify(info)
    except Exception as e:
        logger.error(f"컬렉션 정보 조회 오류: {e}")
        return jsonify({'error': '컬렉션 정보 조회 중 오류가 발생했습니다.'}), 500

@app.route('/api/collection/clear', methods=['DELETE'])
def clear_collection():
    """컬렉션 데이터 삭제 API"""
    try:
        success = search_service.clear_collection()
        if success:
            return jsonify({'message': '컬렉션이 성공적으로 삭제되었습니다.'})
        else:
            return jsonify({'error': '컬렉션 삭제에 실패했습니다.'}), 500
    except Exception as e:
        logger.error(f"컬렉션 삭제 오류: {e}")
        return jsonify({'error': '컬렉션 삭제 중 오류가 발생했습니다.'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """헬스 체크 API"""
    try:
        info = search_service.get_collection_info()
        return jsonify({
            'status': 'healthy',
            'collection': info
        })
    except Exception as e:
        logger.error(f"헬스 체크 오류: {e}")
        return jsonify({
            'status': 'unhealthy',
            'error': str(e)
        }), 500

if __name__ == '__main__':
    logger.info("Flask 애플리케이션 시작")
    app.run(debug=True, host='0.0.0.0', port=5003)

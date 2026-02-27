from flask import Blueprint, request, jsonify
from services.analysis_service import process_analysis_request
from utils.logger import get_logger

logger = get_logger(__name__)
chat_bp = Blueprint('chat_bp', __name__)

@chat_bp.route('/analyze', methods=['POST'])
def analyze_chat():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON payload"}), 400
        
    dataset_id = data.get('dataset_id')
    question = data.get('question')
    
    if not dataset_id or not question:
        return jsonify({"error": "dataset_id and question are required"}), 400
        
    try:
        result = process_analysis_request(dataset_id, question)
        return jsonify(result), 200
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 404
    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}")
        return jsonify({"error": "Failed to process analysis request"}), 500

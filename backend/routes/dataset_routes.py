from flask import Blueprint, request, jsonify
from schemas.validation import validate_csv
from services.dataset_service import process_and_save_dataset
from utils.logger import get_logger

logger = get_logger(__name__)
dataset_bp = Blueprint('dataset_bp', __name__)

@dataset_bp.route('/upload', methods=['POST'])
def upload_dataset():
    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    is_valid, error_msg = validate_csv(file)
    if not is_valid:
        return jsonify({"error": error_msg}), 400
        
    try:
        result = process_and_save_dataset(file)
        return jsonify(result), 200
    except Exception as e:
        logger.error(f"Error uploading dataset: {str(e)}")
        return jsonify({"error": "Failed to process dataset"}), 500

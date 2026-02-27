import os
from werkzeug.utils import secure_filename
from models.database_models import Dataset
from database.db import db
from utils.logger import get_logger
from flask import current_app

logger = get_logger(__name__)

def process_and_save_dataset(file) -> dict:
    filename = secure_filename(file.filename)
    upload_folder = current_app.config['UPLOAD_FOLDER']
    file_path = os.path.join(upload_folder, filename)
    
    # Save the file to the local directory
    file.save(file_path)
    logger.info(f"Saved file {filename} to {file_path}")

    # Database entry
    dataset = Dataset(name=filename, file_path=file_path)
    db.session.add(dataset)
    db.session.commit()

    logger.info(f"Dataset {dataset.id} created in database")
    
    return {
        "dataset_id": dataset.id,
        "name": dataset.name,
        "message": "Dataset uploaded successfully"
    }

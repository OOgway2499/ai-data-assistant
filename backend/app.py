import os
from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from database.db import db
from models.database_models import Dataset, Query
from routes.dataset_routes import dataset_bp
from routes.chat_routes import chat_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    CORS(app)

    # Make sure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(dataset_bp, url_prefix='/datasets')
    app.register_blueprint(chat_bp, url_prefix='/chat')

    @app.route('/health', methods=['GET'])
    def health_check():
        return jsonify({"status": "healthy"}), 200

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)

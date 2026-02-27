from models.database_models import Dataset, Query
from database.db import db
from agents.ai_agent import AIAgent
from utils.logger import get_logger

logger = get_logger(__name__)

def process_analysis_request(dataset_id: int, question: str) -> dict:
    dataset = Dataset.query.get(dataset_id)
    if not dataset:
        raise ValueError("Dataset not found")
        
    agent = AIAgent()
    ai_response = agent.analyze(dataset.file_path, question)
    
    # Store the query and response
    query_record = Query(
        dataset_id=dataset_id,
        question=question,
        ai_response=ai_response
    )
    db.session.add(query_record)
    db.session.commit()
    
    logger.info(f"Query {query_record.id} saved for dataset {dataset_id}")
    
    return {
        "query_id": query_record.id,
        "dataset_id": dataset_id,
        "question": question,
        "response": ai_response
    }

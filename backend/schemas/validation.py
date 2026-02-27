import pandas as pd
from werkzeug.datastructures import FileStorage

def validate_csv(file: FileStorage) -> tuple[bool, str]:
    if not file.filename.endswith('.csv'):
        return False, "File must be a CSV"
    
    try:
        # Just peak at it slightly to ensure pandas can read it
        pd.read_csv(file.stream, nrows=5, encoding='utf-8', encoding_errors='replace')
        file.stream.seek(0)
        return True, ""
    except Exception as e:
        return False, f"Invalid CSV file: {str(e)}"

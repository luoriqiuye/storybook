import json
from typing import TypeVar, Type
from pydantic import BaseModel

T = TypeVar('T')


def parse_and_validate_json(json_str: str, model: Type[T]) -> T:
    """Parse and validate JSON string against a Pydantic model"""
    try:
        # Parse JSON string
        json_data = json.loads(json_str)
        
        # Validate and convert to Pydantic model
        return model(**json_data)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {str(e)}")
    except Exception as e:
        raise ValueError(f"Validation error: {str(e)}")

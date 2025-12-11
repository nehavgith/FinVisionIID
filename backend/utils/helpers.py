import json
from typing import Any, Dict, List, Optional
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def format_currency(amount: float) -> str:
    """Format a number as a currency string."""
    return f"${amount:,.2f}"

def parse_date(date_str: str, fmt: str = "%Y-%m-%d") -> Optional[datetime]:
    """Parse a date string into a datetime object."""
    try:
        return datetime.strptime(date_str, fmt)
    except (ValueError, TypeError):
        logger.warning(f"Failed to parse date: {date_str}")
        return None

def format_date(date_obj: datetime, fmt: str = "%Y-%m-%d") -> str:
    """Format a datetime object as a string."""
    return date_obj.strftime(fmt)

def calculate_percentage(part: float, whole: float) -> float:
    """Calculate the percentage of part relative to whole."""
    if whole == 0:
        return 0.0
    return (part / whole) * 100

def validate_json(data: str) -> bool:
    """Check if a string is valid JSON."""
    try:
        json.loads(data)
        return True
    except json.JSONDecodeError:
        return False

def filter_none_values(data: Dict[str, Any]) -> Dict[str, Any]:
    """Remove None values from a dictionary."""
    return {k: v for k, v in data.items() if v is not None}

def chunk_list(lst: List[Any], n: int) -> List[List[Any]]:
    """Split a list into chunks of size n."""
    return [lst[i:i + n] for i in range(0, len(lst), n)]

def get_timestamp() -> str:
    """Get current timestamp in ISO format."""
    return datetime.utcnow().isoformat()

def log_error(error: Exception, context: str = ""):
    """Log an error with context."""
    error_msg = f"{context}: {str(error)}" if context else str(error)
    logger.error(error_msg)
    logger.debug(f"Error details: {error}", exc_info=True)

def sanitize_input(input_str: str, max_length: int = 255) -> str:
    """Sanitize and truncate user input."""
    if not isinstance(input_str, str):
        return ""
    return input_str.strip()[:max_length]

class APIError(Exception):
    """Custom exception for API errors."""
    def __init__(self, message: str, status_code: int = 400, payload: Any = None):
        super().__init__()
        self.message = message
        self.status_code = status_code
        self.payload = payload

    def to_dict(self) -> Dict[str, Any]:
        """Convert the exception to a dictionary."""
        rv = dict(self.payload or ())
        rv['message'] = self.message
        rv['status'] = 'error'
        rv['code'] = self.status_code
        return rv

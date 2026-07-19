"""Helper Utility Functions"""
from datetime import datetime, timedelta


def get_days_pending(created_date: datetime) -> int:
    """Calculate days since creation"""
    return (datetime.utcnow() - created_date).days


def is_overdue(reminder_date: datetime) -> bool:
    """Check if reminder date is overdue"""
    return reminder_date < datetime.utcnow()


def add_business_days(start_date: datetime, days: int) -> datetime:
    """Add business days to a date (excluding weekends)"""
    current = start_date
    remaining = days
    
    while remaining > 0:
        current += timedelta(days=1)
        if current.weekday() < 5:  # 0-4 are Monday-Friday
            remaining -= 1
    
    return current

#!/usr/bin/env python
"""Initialize the database"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from backend.app.database import Base, engine
from backend.app.models import Shareholder, Company, Folio, Case, Document, Reminder


def init_db():
    """Create all tables"""
    print("Initializing database...")
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully!")


if __name__ == "__main__":
    init_db()

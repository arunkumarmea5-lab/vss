#!/usr/bin/env python
"""Seed the database with sample data"""
import sys
import os
from datetime import datetime, timedelta

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from backend.app.database import SessionLocal
from backend.app.models import Shareholder, Company, Folio, Case, RequestTypeEnum, StatusEnum


def seed_db():
    """Add sample data to database"""
    db = SessionLocal()
    
    try:
        # Create sample shareholders
        shareholder1 = Shareholder(
            name="John Doe",
            email="john.doe@example.com",
            phone="+1-555-0001",
            address="123 Main St, City, State"
        )
        shareholder2 = Shareholder(
            name="Jane Smith",
            email="jane.smith@example.com",
            phone="+1-555-0002",
            address="456 Oak Ave, City, State"
        )
        
        db.add(shareholder1)
        db.add(shareholder2)
        db.commit()
        
        # Create sample companies
        company1 = Company(
            name="Tech Solutions Inc.",
            rta_name="NSDL",
            registration_number="CSR-001",
            email="info@techsolutions.com",
            phone="+1-555-1000",
            shareholder_id=shareholder1.id
        )
        company2 = Company(
            name="Finance Corp",
            rta_name="CDSL",
            registration_number="CSR-002",
            email="info@financecorp.com",
            phone="+1-555-1001",
            shareholder_id=shareholder2.id
        )
        
        db.add(company1)
        db.add(company2)
        db.commit()
        
        # Create sample folios
        folio1 = Folio(
            folio_number="F001",
            company_id=company1.id,
            shareholder_id=shareholder1.id,
            request_type=RequestTypeEnum.NEW,
            dispatch_date=datetime.utcnow(),
            reminder_date=datetime.utcnow() + timedelta(days=7),
            status=StatusEnum.PENDING
        )
        folio2 = Folio(
            folio_number="F002",
            company_id=company2.id,
            shareholder_id=shareholder2.id,
            request_type=RequestTypeEnum.UPDATE,
            dispatch_date=datetime.utcnow(),
            reminder_date=datetime.utcnow() + timedelta(days=14),
            status=StatusEnum.IN_PROGRESS
        )
        
        db.add(folio1)
        db.add(folio2)
        db.commit()
        
        # Create sample cases
        case1 = Case(
            folio_id=folio1.id,
            company_id=company1.id,
            status=StatusEnum.PENDING,
            description="Initial processing of shareholder documents",
            assigned_to="Team A",
            priority="high",
            documents_submitted=False
        )
        case2 = Case(
            folio_id=folio2.id,
            company_id=company2.id,
            status=StatusEnum.IN_PROGRESS,
            description="Update request processing",
            assigned_to="Team B",
            priority="medium",
            documents_submitted=True
        )
        
        db.add(case1)
        db.add(case2)
        db.commit()
        
        print("Database seeded successfully!")
        print(f"Created {2} shareholders")
        print(f"Created {2} companies")
        print(f"Created {2} folios")
        print(f"Created {2} cases")
    
    except Exception as e:
        print(f"Error seeding database: {str(e)}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_db()

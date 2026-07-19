"""Dashboard API Endpoints"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from ..database import get_db
from ..models import Shareholder, Company, Folio, Case, Document, Reminder, StatusEnum
from ..schemas import DashboardStats, PendingCaseSummary

router = APIRouter()


@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    
    total_shareholders = db.query(func.count(Shareholder.id)).scalar() or 0
    total_companies = db.query(func.count(Company.id)).scalar() or 0
    total_folios = db.query(func.count(Folio.id)).scalar() or 0
    
    pending_cases = db.query(func.count(Case.id)).filter(
        Case.status.in_([StatusEnum.PENDING, StatusEnum.IN_PROGRESS])
    ).scalar() or 0
    
    completed_cases = db.query(func.count(Case.id)).filter(
        Case.status == StatusEnum.COMPLETED
    ).scalar() or 0
    
    documents_count = db.query(func.count(Document.id)).scalar() or 0
    
    pending_reminders = db.query(func.count(Reminder.id)).filter(
        Reminder.sent == False
    ).scalar() or 0
    
    return DashboardStats(
        total_shareholders=total_shareholders,
        total_companies=total_companies,
        total_folios=total_folios,
        pending_cases=pending_cases,
        completed_cases=completed_cases,
        documents_count=documents_count,
        pending_reminders=pending_reminders
    )


@router.get("/pending-cases")
async def get_pending_cases_summary(db: Session = Depends(get_db)):
    """Get pending cases with summary information"""
    
    cases = db.query(
        Case.id,
        Folio.folio_number,
        Company.name,
        Case.status,
        Case.priority,
        Case.assigned_to
    ).join(Folio, Case.folio_id == Folio.id).join(
        Company, Case.company_id == Company.id
    ).filter(
        Case.status.in_([StatusEnum.PENDING, StatusEnum.IN_PROGRESS])
    ).all()
    
    result = []
    for case in cases:
        # Calculate days pending
        days_pending = (datetime.utcnow() - case[4]).days if case[4] else 0
        
        result.append({
            "case_id": case[0],
            "folio_number": case[1],
            "company_name": case[2],
            "status": case[3],
            "priority": case[4],
            "days_pending": days_pending,
            "assigned_to": case[5]
        })
    
    return result


@router.get("/recent-activity")
async def get_recent_activity(db: Session = Depends(get_db), days: int = 7):
    """Get recent activity (cases updated in last N days)"""
    
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    
    recent_cases = db.query(Case).filter(
        Case.updated_at >= cutoff_date
    ).order_by(Case.updated_at.desc()).limit(10).all()
    
    return [
        {
            "case_id": case.id,
            "status": case.status,
            "updated_at": case.updated_at,
            "priority": case.priority
        }
        for case in recent_cases
    ]

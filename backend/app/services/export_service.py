"""Export Service for generating reports"""
import pandas as pd
from io import BytesIO
from datetime import datetime
from sqlalchemy.orm import Session
from ..models import Case, Folio, Company


def export_cases_to_excel(db: Session, filters: dict = None) -> BytesIO:
    """Export cases to Excel file"""
    
    query = db.query(
        Case.id,
        Folio.folio_number,
        Company.name,
        Case.status,
        Case.priority,
        Case.assigned_to,
        Case.created_at,
        Case.updated_at
    ).join(Folio, Case.folio_id == Folio.id).join(
        Company, Case.company_id == Company.id
    )
    
    # Apply filters if provided
    if filters:
        if filters.get("status"):
            query = query.filter(Case.status == filters["status"])
        if filters.get("priority"):
            query = query.filter(Case.priority == filters["priority"])
    
    cases = query.all()
    
    # Create DataFrame
    df = pd.DataFrame(
        cases,
        columns=["ID", "Folio Number", "Company", "Status", "Priority", "Assigned To", "Created", "Updated"]
    )
    
    # Create Excel file
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Cases")
    
    output.seek(0)
    return output


def export_folios_to_excel(db: Session) -> BytesIO:
    """Export folios to Excel file"""
    
    folios = db.query(
        Folio.folio_number,
        Folio.request_type,
        Company.name,
        Folio.status,
        Folio.dispatch_date,
        Folio.reminder_date,
        Folio.created_at
    ).join(Company, Folio.company_id == Company.id).all()
    
    # Create DataFrame
    df = pd.DataFrame(
        folios,
        columns=["Folio Number", "Request Type", "Company", "Status", "Dispatch Date", "Reminder Date", "Created"]
    )
    
    # Create Excel file
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Folios")
    
    output.seek(0)
    return output

"""Pydantic Schemas for Request/Response Validation"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr
from enum import Enum


class RequestTypeEnum(str, Enum):
    NEW = "new"
    UPDATE = "update"
    RENEWAL = "renewal"
    CANCELLATION = "cancellation"


class StatusEnum(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    UNDER_REVIEW = "under_review"
    COMPLETED = "completed"
    ON_HOLD = "on_hold"
    CLOSED = "closed"


# ============= Shareholder Schemas =============
class ShareholderBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    address: Optional[str] = None


class ShareholderCreate(ShareholderBase):
    pass


class ShareholderUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class ShareholderResponse(ShareholderBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============= Company Schemas =============
class CompanyBase(BaseModel):
    name: str
    rta_name: Optional[str] = None
    registration_number: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class CompanyCreate(CompanyBase):
    shareholder_id: Optional[int] = None


class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    rta_name: Optional[str] = None
    registration_number: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class CompanyResponse(CompanyBase):
    id: int
    shareholder_id: Optional[int]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============= Folio Schemas =============
class FolioBase(BaseModel):
    folio_number: str
    company_id: int
    shareholder_id: int
    request_type: RequestTypeEnum = RequestTypeEnum.NEW
    dispatch_date: Optional[datetime] = None
    reminder_date: Optional[datetime] = None
    status: StatusEnum = StatusEnum.PENDING
    notes: Optional[str] = None


class FolioCreate(FolioBase):
    pass


class FolioUpdate(BaseModel):
    folio_number: Optional[str] = None
    request_type: Optional[RequestTypeEnum] = None
    dispatch_date: Optional[datetime] = None
    reminder_date: Optional[datetime] = None
    status: Optional[StatusEnum] = None
    notes: Optional[str] = None


class FolioResponse(FolioBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============= Case Schemas =============
class CaseBase(BaseModel):
    folio_id: int
    company_id: int
    status: StatusEnum = StatusEnum.PENDING
    description: Optional[str] = None
    assigned_to: Optional[str] = None
    priority: str = "medium"
    documents_submitted: bool = False


class CaseCreate(CaseBase):
    pass


class CaseUpdate(BaseModel):
    status: Optional[StatusEnum] = None
    description: Optional[str] = None
    assigned_to: Optional[str] = None
    priority: Optional[str] = None
    documents_submitted: Optional[bool] = None
    completion_date: Optional[datetime] = None


class CaseResponse(CaseBase):
    id: int
    completion_date: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============= Document Schemas =============
class DocumentBase(BaseModel):
    folio_id: int
    file_name: str
    file_type: Optional[str] = None


class DocumentCreate(DocumentBase):
    file_size: Optional[float] = None
    uploaded_by: Optional[str] = None


class DocumentResponse(DocumentCreate):
    id: int
    file_path: str
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============= Reminder Schemas =============
class ReminderBase(BaseModel):
    case_id: int
    reminder_date: datetime
    email_recipient: EmailStr
    subject: Optional[str] = None
    message: Optional[str] = None


class ReminderCreate(ReminderBase):
    pass


class ReminderResponse(ReminderBase):
    id: int
    sent: bool
    sent_at: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============= Dashboard Schemas =============
class DashboardStats(BaseModel):
    total_shareholders: int
    total_companies: int
    total_folios: int
    pending_cases: int
    completed_cases: int
    documents_count: int
    pending_reminders: int


class PendingCaseSummary(BaseModel):
    case_id: int
    folio_number: str
    company_name: str
    status: StatusEnum
    priority: str
    days_pending: int
    assigned_to: Optional[str]

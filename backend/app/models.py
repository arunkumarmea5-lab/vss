"""Database Models"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Enum, Float
from sqlalchemy.orm import relationship
from .database import Base
import enum


class RequestTypeEnum(str, enum.Enum):
    """Request type enumeration"""
    NEW = "new"
    UPDATE = "update"
    RENEWAL = "renewal"
    CANCELLATION = "cancellation"


class StatusEnum(str, enum.Enum):
    """Case status enumeration"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    UNDER_REVIEW = "under_review"
    COMPLETED = "completed"
    ON_HOLD = "on_hold"
    CLOSED = "closed"


class Shareholder(Base):
    """Shareholder Model"""
    __tablename__ = "shareholders"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone = Column(String(20))
    address = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    companies = relationship("Company", back_populates="shareholder")
    folios = relationship("Folio", back_populates="shareholder")


class Company(Base):
    """Company Model"""
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    rta_name = Column(String(255))  # Registrar and Transfer Agent
    registration_number = Column(String(100), unique=True)
    email = Column(String(255))
    phone = Column(String(20))
    address = Column(Text)
    shareholder_id = Column(Integer, ForeignKey("shareholders.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    shareholder = relationship("Shareholder", back_populates="companies")
    folios = relationship("Folio", back_populates="company")
    cases = relationship("Case", back_populates="company")


class Folio(Base):
    """Folio Model"""
    __tablename__ = "folios"
    
    id = Column(Integer, primary_key=True, index=True)
    folio_number = Column(String(100), unique=True, nullable=False)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    shareholder_id = Column(Integer, ForeignKey("shareholders.id"), nullable=False)
    request_type = Column(Enum(RequestTypeEnum), default=RequestTypeEnum.NEW)
    dispatch_date = Column(DateTime)
    reminder_date = Column(DateTime)
    status = Column(Enum(StatusEnum), default=StatusEnum.PENDING)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    company = relationship("Company", back_populates="folios")
    shareholder = relationship("Shareholder", back_populates="folios")
    documents = relationship("Document", back_populates="folio")
    case = relationship("Case", back_populates="folio", uselist=False)


class Case(Base):
    """Case Model"""
    __tablename__ = "cases"
    
    id = Column(Integer, primary_key=True, index=True)
    folio_id = Column(Integer, ForeignKey("folios.id"), nullable=False, unique=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    status = Column(Enum(StatusEnum), default=StatusEnum.PENDING)
    description = Column(Text)
    assigned_to = Column(String(255))
    priority = Column(String(20), default="medium")  # low, medium, high, urgent
    documents_submitted = Column(Boolean, default=False)
    completion_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    folio = relationship("Folio", back_populates="case")
    company = relationship("Company", back_populates="cases")
    reminders = relationship("Reminder", back_populates="case")


class Document(Base):
    """Document Model"""
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    folio_id = Column(Integer, ForeignKey("folios.id"), nullable=False)
    file_name = Column(String(255), nullable=False)
    file_path = Column(String(500), nullable=False)
    file_size = Column(Float)  # in bytes
    file_type = Column(String(50))  # pdf, xlsx, docx, etc.
    uploaded_by = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    folio = relationship("Folio", back_populates="documents")


class Reminder(Base):
    """Reminder Model"""
    __tablename__ = "reminders"
    
    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    reminder_date = Column(DateTime, nullable=False)
    email_recipient = Column(String(255), nullable=False)
    subject = Column(String(255))
    message = Column(Text)
    sent = Column(Boolean, default=False)
    sent_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    case = relationship("Case", back_populates="reminders")

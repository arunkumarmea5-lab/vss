"""Document API Endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import os
from datetime import datetime

from ..database import get_db
from ..models import Document
from ..schemas import DocumentCreate, DocumentResponse
from ..config import settings

router = APIRouter()

# Ensure upload directory exists
if not os.path.exists(settings.upload_dir):
    os.makedirs(settings.upload_dir)


@router.post("/upload", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    folio_id: int,
    file: UploadFile = File(...),
    uploaded_by: str = "system",
    db: Session = Depends(get_db)
):
    """Upload a document for a folio"""
    # Check file size
    file_size = await file.seek(0, 2)
    if file_size > settings.max_file_size:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File size exceeds maximum allowed size of {settings.max_file_size / 1024 / 1024}MB"
        )
    
    await file.seek(0)
    
    # Generate file path
    file_extension = file.filename.split('.')[-1]
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    new_filename = f"{folio_id}_{timestamp}.{file_extension}"
    file_path = os.path.join(settings.upload_dir, new_filename)
    
    # Save file
    try:
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save file: {str(e)}"
        )
    
    # Create document record
    document = Document(
        folio_id=folio_id,
        file_name=file.filename,
        file_path=file_path,
        file_size=file_size,
        file_type=file_extension,
        uploaded_by=uploaded_by
    )
    
    db.add(document)
    db.commit()
    db.refresh(document)
    return document


@router.get("/folio/{folio_id}", response_model=List[DocumentResponse])
async def get_folio_documents(
    folio_id: int,
    db: Session = Depends(get_db)
):
    """Get all documents for a folio"""
    documents = db.query(Document).filter(Document.folio_id == folio_id).all()
    return documents


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """Get document by ID"""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    return document


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    """Delete document"""
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    # Delete file from filesystem
    try:
        if os.path.exists(document.file_path):
            os.remove(document.file_path)
    except Exception as e:
        print(f"Error deleting file: {str(e)}")
    
    # Delete record from database
    db.delete(document)
    db.commit()

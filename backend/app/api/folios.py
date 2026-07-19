"""Folio API Endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import Folio
from ..schemas import FolioCreate, FolioUpdate, FolioResponse

router = APIRouter()


@router.post("/", response_model=FolioResponse, status_code=status.HTTP_201_CREATED)
async def create_folio(
    folio: FolioCreate,
    db: Session = Depends(get_db)
):
    """Create a new folio"""
    existing = db.query(Folio).filter(Folio.folio_number == folio.folio_number).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Folio number already exists"
        )
    
    db_folio = Folio(**folio.dict())
    db.add(db_folio)
    db.commit()
    db.refresh(db_folio)
    return db_folio


@router.get("/", response_model=List[FolioResponse])
async def get_folios(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all folios"""
    folios = db.query(Folio).offset(skip).limit(limit).all()
    return folios


@router.get("/search/{folio_number}", response_model=FolioResponse)
async def search_folio(
    folio_number: str,
    db: Session = Depends(get_db)
):
    """Search folio by number"""
    folio = db.query(Folio).filter(Folio.folio_number == folio_number).first()
    if not folio:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Folio not found"
        )
    return folio


@router.get("/{folio_id}", response_model=FolioResponse)
async def get_folio(
    folio_id: int,
    db: Session = Depends(get_db)
):
    """Get folio by ID"""
    folio = db.query(Folio).filter(Folio.id == folio_id).first()
    if not folio:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Folio not found"
        )
    return folio


@router.put("/{folio_id}", response_model=FolioResponse)
async def update_folio(
    folio_id: int,
    folio_update: FolioUpdate,
    db: Session = Depends(get_db)
):
    """Update folio"""
    folio = db.query(Folio).filter(Folio.id == folio_id).first()
    if not folio:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Folio not found"
        )
    
    update_data = folio_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(folio, field, value)
    
    db.commit()
    db.refresh(folio)
    return folio


@router.delete("/{folio_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_folio(
    folio_id: int,
    db: Session = Depends(get_db)
):
    """Delete folio"""
    folio = db.query(Folio).filter(Folio.id == folio_id).first()
    if not folio:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Folio not found"
        )
    
    db.delete(folio)
    db.commit()

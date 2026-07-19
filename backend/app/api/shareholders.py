"""Shareholder API Endpoints"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models import Shareholder
from ..schemas import ShareholderCreate, ShareholderUpdate, ShareholderResponse

router = APIRouter()


@router.post("/", response_model=ShareholderResponse, status_code=status.HTTP_201_CREATED)
async def create_shareholder(
    shareholder: ShareholderCreate,
    db: Session = Depends(get_db)
):
    """Create a new shareholder"""
    # Check if email already exists
    existing = db.query(Shareholder).filter(Shareholder.email == shareholder.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    db_shareholder = Shareholder(**shareholder.dict())
    db.add(db_shareholder)
    db.commit()
    db.refresh(db_shareholder)
    return db_shareholder


@router.get("/", response_model=List[ShareholderResponse])
async def get_shareholders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all shareholders"""
    shareholders = db.query(Shareholder).offset(skip).limit(limit).all()
    return shareholders


@router.get("/{shareholder_id}", response_model=ShareholderResponse)
async def get_shareholder(
    shareholder_id: int,
    db: Session = Depends(get_db)
):
    """Get shareholder by ID"""
    shareholder = db.query(Shareholder).filter(Shareholder.id == shareholder_id).first()
    if not shareholder:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shareholder not found"
        )
    return shareholder


@router.put("/{shareholder_id}", response_model=ShareholderResponse)
async def update_shareholder(
    shareholder_id: int,
    shareholder_update: ShareholderUpdate,
    db: Session = Depends(get_db)
):
    """Update shareholder"""
    shareholder = db.query(Shareholder).filter(Shareholder.id == shareholder_id).first()
    if not shareholder:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shareholder not found"
        )
    
    update_data = shareholder_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(shareholder, field, value)
    
    db.commit()
    db.refresh(shareholder)
    return shareholder


@router.delete("/{shareholder_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_shareholder(
    shareholder_id: int,
    db: Session = Depends(get_db)
):
    """Delete shareholder"""
    shareholder = db.query(Shareholder).filter(Shareholder.id == shareholder_id).first()
    if not shareholder:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shareholder not found"
        )
    
    db.delete(shareholder)
    db.commit()

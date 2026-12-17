from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix='/api', tags=['ERP Modules'])

@router.get('/projects', response_model=List[schemas.SiteProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return db.query(models.SiteProject).order_by(models.SiteProject.id.desc()).all()

@router.post('/projects', response_model=schemas.SiteProjectOut, status_code=201)
def create_projects(payload: schemas.SiteProjectCreate, db: Session = Depends(get_db)):
    item = models.SiteProject(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/projects/{item_id}', status_code=204)
def delete_projects(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.SiteProject).filter(models.SiteProject.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Site Project not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/ra_bills', response_model=List[schemas.RaBillOut])
def list_ra_bills(db: Session = Depends(get_db)):
    return db.query(models.RaBill).order_by(models.RaBill.id.desc()).all()

@router.post('/ra_bills', response_model=schemas.RaBillOut, status_code=201)
def create_ra_bills(payload: schemas.RaBillCreate, db: Session = Depends(get_db)):
    item = models.RaBill(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/ra_bills/{item_id}', status_code=204)
def delete_ra_bills(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.RaBill).filter(models.RaBill.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='RA Bill not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/materials', response_model=List[schemas.MaterialGrnOut])
def list_materials(db: Session = Depends(get_db)):
    return db.query(models.MaterialGrn).order_by(models.MaterialGrn.id.desc()).all()

@router.post('/materials', response_model=schemas.MaterialGrnOut, status_code=201)
def create_materials(payload: schemas.MaterialGrnCreate, db: Session = Depends(get_db)):
    item = models.MaterialGrn(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/materials/{item_id}', status_code=204)
def delete_materials(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.MaterialGrn).filter(models.MaterialGrn.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Material GRN not found')
    db.delete(item)
    db.commit()
    return None

@router.get('/boq', response_model=List[schemas.BoqItemOut])
def list_boq(db: Session = Depends(get_db)):
    return db.query(models.BoqItem).order_by(models.BoqItem.id.desc()).all()

@router.post('/boq', response_model=schemas.BoqItemOut, status_code=201)
def create_boq(payload: schemas.BoqItemCreate, db: Session = Depends(get_db)):
    item = models.BoqItem(**payload.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.delete('/boq/{item_id}', status_code=204)
def delete_boq(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.BoqItem).filter(models.BoqItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail='BOQ Item not found')
    db.delete(item)
    db.commit()
    return None


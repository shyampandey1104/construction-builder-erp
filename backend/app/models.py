from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database import Base

class SiteProject(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    project_code = Column(String(255), nullable=False)
    project_name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)
    budget_lakhs = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class RaBill(Base):
    __tablename__ = "ra_bills"
    id = Column(Integer, primary_key=True, index=True)
    bill_no = Column(String(255), nullable=False)
    contractor = Column(String(255), nullable=False)
    site_code = Column(String(255), nullable=False)
    certified_amount = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class MaterialGrn(Base):
    __tablename__ = "materials"
    id = Column(Integer, primary_key=True, index=True)
    grn_no = Column(String(255), nullable=False)
    material = Column(String(255), nullable=False)
    supplier = Column(String(255), nullable=False)
    quantity = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class BoqItem(Base):
    __tablename__ = "boq"
    id = Column(Integer, primary_key=True, index=True)
    boq_code = Column(String(255), nullable=False)
    work_item = Column(String(255), nullable=False)
    unit = Column(String(255), nullable=False)
    estimated_cost = Column(Float, nullable=False)
    status = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


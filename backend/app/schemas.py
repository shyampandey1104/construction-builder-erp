from typing import Optional
from pydantic import BaseModel, ConfigDict

class SiteProjectBase(BaseModel):
    project_code: str
    project_name: str
    location: str
    budget_lakhs: float
    status: str

class SiteProjectCreate(SiteProjectBase):
    pass

class SiteProjectOut(SiteProjectBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class RaBillBase(BaseModel):
    bill_no: str
    contractor: str
    site_code: str
    certified_amount: float
    status: str

class RaBillCreate(RaBillBase):
    pass

class RaBillOut(RaBillBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class MaterialGrnBase(BaseModel):
    grn_no: str
    material: str
    supplier: str
    quantity: float
    status: str

class MaterialGrnCreate(MaterialGrnBase):
    pass

class MaterialGrnOut(MaterialGrnBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BoqItemBase(BaseModel):
    boq_code: str
    work_item: str
    unit: str
    estimated_cost: float
    status: str

class BoqItemCreate(BoqItemBase):
    pass

class BoqItemOut(BoqItemBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


from sqlalchemy.orm import Session
from app import models

def seed_initial_data(db: Session):
    if db.query(models.SiteProject).count() == 0:
        for row in [{'project_code': 'SITE-MUM-01', 'project_name': 'Skyline Greens Tower B', 'location': 'Thane West, Mumbai', 'budget_lakhs': 2400, 'status': 'In Progress'}, {'project_code': 'SITE-PUN-02', 'project_name': 'Emerald Commercial Hub', 'location': 'Hinjewadi, Pune', 'budget_lakhs': 1850, 'status': 'In Progress'}, {'project_code': 'SITE-SUR-03', 'project_name': 'Riverfront Villas Phase 1', 'location': 'Vesu, Surat', 'budget_lakhs': 1120, 'status': 'Active'}]:
            db.add(models.SiteProject(**row))
    if db.query(models.RaBill).count() == 0:
        for row in [{'bill_no': 'RA-2026-041', 'contractor': 'Shree Ganesh Civil Works', 'site_code': 'SITE-MUM-01', 'certified_amount': 1850000, 'status': 'Approved'}, {'bill_no': 'RA-2026-042', 'contractor': 'Apex MEP Contractors', 'site_code': 'SITE-PUN-02', 'certified_amount': 940000, 'status': 'Pending'}]:
            db.add(models.RaBill(**row))
    if db.query(models.MaterialGrn).count() == 0:
        for row in [{'grn_no': 'GRN-771', 'material': 'TMT Steel Fe550D 16mm (MT)', 'supplier': 'Tata Tiscon Dealer', 'quantity': 45, 'status': 'Approved'}, {'grn_no': 'GRN-772', 'material': 'OPC 53 Grade Cement (Bags)', 'supplier': 'UltraTech Depot', 'quantity': 1200, 'status': 'Approved'}]:
            db.add(models.MaterialGrn(**row))
    if db.query(models.BoqItem).count() == 0:
        for row in [{'boq_code': 'BOQ-RCC-01', 'work_item': 'M35 Grade RCC Slab Casting', 'unit': 'Cu.M', 'estimated_cost': 4200000, 'status': 'Active'}, {'boq_code': 'BOQ-FIN-09', 'work_item': 'External Texture & Weatherproof Paint', 'unit': 'Sq.Ft', 'estimated_cost': 1650000, 'status': 'Approved'}]:
            db.add(models.BoqItem(**row))
    db.commit()

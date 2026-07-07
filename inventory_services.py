from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import InventoryModel
def create_inventory_service(
    db: Session,
    warehouse_code: str,
    location: str
):
    inventory = db.query(InventoryModel).filter(
        InventoryModel.warehouse_code == warehouse_code
    ).first()
    if inventory:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )
    new_inventory = InventoryModel(
        warehouse_code=warehouse_code,
        location=location
    )
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)
    return new_inventory
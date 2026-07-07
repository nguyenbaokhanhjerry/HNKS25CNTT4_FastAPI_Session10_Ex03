# PHẦN 1: PHÂN TÍCH BÀI TOÁN
# 1. Input
# API nhận dữ liệu từ Client gồm:
# - warehouse_code: str
# - location: str
# 2. Output khi thành công
# - Thêm mới một phiếu kho vận vào MySQL
# - Lưu dữ liệu xuống bảng inventories
# - Trả về HTTP Status Code: 201 Created
# - Trả về thông tin phiếu kho vừa tạo
# 3. Output khi thất bại
# - Nếu warehouse_code đã tồn tại:
#       HTTP 400 Bad Request
#       "Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
# - Nếu dữ liệu không hợp lệ: FastAPI tự động trả lỗi Validation Error
# PHẦN 2: ĐỀ XUẤT GIẢI PHÁP
# Bước 1:
# Mở Session kết nối tới MySQL
# Bước 2:
# Thực hiện SELECT bằng câu lệnh: db.query(InventoryModel).filter(...) để kiểm tra warehouse_code đã tồn tại hay chưa
# Bước 3:
# Nếu đã tồn tại
# -> raise HTTPException(status_code=400)
# Bước 4:
# Nếu chưa tồn tại
# -> Tạo InventoryModel mới
# Bước 5:
# Thêm dữ liệu vào Session bằng db.add()
# Bước 6:
# Ghi dữ liệu xuống MySQL bằng db.commit()
# Bước 7:
# refresh() để lấy dữ liệu mới nhất từ Database
# Bước 8:
# Trả về HTTP 201 Created cùng thông tin phiếu kho vừa tạo
# Bước 9:
# Đóng Session bằng db.close() trong finally để giải phóng kết nối


from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db, engine
from models import Base
from inventory_services import create_inventory_service
Base.metadata.create_all(bind=engine)
app = FastAPI()
class InventoryCreate(BaseModel):
    warehouse_code: str
    location: str
@app.post("/inventories", status_code=status.HTTP_201_CREATED)
def create_inventory(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):
    new_inventory = create_inventory_service(
        db,
        inventory.warehouse_code,
        inventory.location
    )
    return {
        "message": "Create inventory successfully",
        "data": new_inventory
    }
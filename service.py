"""
Service layer: chua toan bo logic nghiep vu cap nhat don giao hang.
Tach rieng khoi lop API (main.py) de:
- Route (main.py) chi lo nhan request / tra response.
- Service (file nay) lo xu ly nghiep vu: tim ban ghi, kiem tra, cap nhat, commit.
Giup code de test va de tai su dung lai o noi khac (vi du: goi tu 1 job nen).
"""

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import ShipmentModel
from schemas import ShipmentUpdate


def find_shipment_by_id(db: Session, shipment_id: int):
    """Tim don giao hang theo id, tra ve None neu khong ton tai."""
    return db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first()


def update_shipment_service(db: Session, shipment_id: int, shipment_update: ShipmentUpdate) -> ShipmentModel:
    """
    Xu ly nghiep vu cap nhat don giao hang.

    Cac buoc:
    1. Tim don giao hang theo shipment_id.
    2. Neu khong tim thay -> raise HTTPException 404.
    3. Neu tim thay -> cap nhat receiver_name, delivery_address.
    4. Goi db.commit() de luu that vao MySQL.
    5. Goi db.refresh(shipment) de lay du lieu moi nhat.
    6. Tra ve doi tuong shipment sau khi cap nhat.
    """
    # Buoc 1: Tim don giao hang theo id
    shipment = find_shipment_by_id(db, shipment_id)

    # Buoc 2: Khong tim thay -> 404
    if shipment is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found")

    # Buoc 3: Cap nhat du lieu moi vao object da duoc SQLAlchemy theo doi
    shipment.receiver_name = shipment_update.receiver_name
    shipment.delivery_address = shipment_update.delivery_address

    # Buoc 4: Luu thay doi that vao MySQL
    db.commit()

    # Buoc 5: Lay lai du lieu moi nhat tu database sau khi commit
    db.refresh(shipment)

    # Buoc 6: Tra ve doi tuong da cap nhat cho tang goi (main.py) xu ly response
    return shipment

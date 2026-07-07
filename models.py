"""
Model ORM cho bang shipments trong MySQL.
"""

from sqlalchemy import Column, Integer, String

from database import Base


class ShipmentModel(Base):
    """Model ORM anh xa toi bang shipments."""
    __tablename__ = "shipments"

    id = Column(Integer, primary_key=True)
    tracking_code = Column(String(50), unique=True, nullable=False)
    receiver_name = Column(String(100), nullable=False)
    delivery_address = Column(String(255), nullable=False)

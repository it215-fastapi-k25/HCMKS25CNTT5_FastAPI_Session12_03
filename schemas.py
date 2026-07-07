"""
Schema Pydantic cho du lieu client gui len khi cap nhat don giao hang.
"""

from pydantic import BaseModel


class ShipmentUpdate(BaseModel):
    receiver_name: str
    delivery_address: str

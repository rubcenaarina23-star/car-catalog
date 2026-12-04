# backend/app/models/sale.py
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    sale_date = Column(DateTime, default=func.now())
    final_price = Column(Float, nullable=False)
    discount_type = Column(String(20), nullable=False)  # 'cash', 'credit', 'trade_in'
    discount_amount = Column(Float, default=0.0)

    vehicle = relationship("Vehicle")
    client = relationship("Client")
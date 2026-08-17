from sqlalchemy import Column, String, Integer
from app.db.database import Base


class MedicalStaff(Base):
    __tablename__ = "medical_staff"

    staff_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(30), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)

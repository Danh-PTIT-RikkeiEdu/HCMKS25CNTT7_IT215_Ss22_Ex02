from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.schemas.schemas import RegisterRequest, LoginRequest
from app.models.staff import MedicalStaff
from app.core.security import hash_password, verify_password, create_access_token

DUMMY_HASH = "$2b$12$CwTycUXWue0Thq9StjUM0uJ8Q0uZ9x3k3g3v9k9k9k9k9k9k9k9k9"


def create_staff_account(db: Session, staff_data: RegisterRequest):
    existing_staff = db.query(MedicalStaff).filter(MedicalStaff.username == staff_data.username).first()
    if existing_staff:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tên đăng nhập đã tồn tại"
        )

    hashed_password = hash_password(staff_data.password)

    new_staff = MedicalStaff(
        username=staff_data.username,
        hashed_password=hashed_password,
        role=staff_data.role
    )

    db.add(new_staff)
    db.commit()
    db.refresh(new_staff)

    return new_staff


def authenticate_staff(db: Session, staff_data: LoginRequest):
    existing_staff = db.query(MedicalStaff).filter(MedicalStaff.username == staff_data.username).first()

    hashed_password = str(existing_staff.hashed_password) if existing_staff else DUMMY_HASH
    password_ok = verify_password(staff_data.password, hashed_password)

    if not existing_staff or not password_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Thông tin đăng nhập không chính xác"
        )

    access_token = create_access_token(
        username=str(existing_staff.username),
        role=str(existing_staff.role)
    )

    return access_token

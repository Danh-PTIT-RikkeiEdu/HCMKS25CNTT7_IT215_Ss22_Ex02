from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.schemas import RegisterRequest, LoginRequest, MessageResponse, TokenResponse
from app.services import services
from app.core.security import ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter(
    prefix="/api/v1/medical",
    tags=["Medical Authentication"]
)


@router.post("/register", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
def register(staff_data: RegisterRequest, db: Session = Depends(get_db)):
    new_staff = services.create_staff_account(db=db, staff_data=staff_data)
    return {"message": f"Đăng ký thành công cho {new_staff.username} với vai trò {new_staff.role}"}


@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(staff_data: LoginRequest, db: Session = Depends(get_db)):
    access_token = services.authenticate_staff(db=db, staff_data=staff_data)
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }

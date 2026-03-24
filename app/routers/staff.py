from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.staff import Staff
from app.schemas.schemas import StaffCreate, StaffResponse
from app.dependencies import admin_required, get_current_user

router = APIRouter(prefix="/staff", tags=["Staff"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/create", response_model=StaffResponse)
def create_staff(data: StaffCreate, user=Depends(admin_required), db: Session = Depends(get_db)):
    obj = Staff(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/", response_model=list[StaffResponse])
def get_staff(user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Staff).all()

@router.get("/{staff_id}", response_model=StaffResponse)
def get_one_staff(
    staff_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()

    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")

    return staff


# ================= PUT =================
@router.put("/{staff_id}", response_model=StaffResponse)
def update_staff(
    staff_id: int,
    updated_data: StaffCreate,
    user=Depends(admin_required),
    db: Session = Depends(get_db)
):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()

    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")

    for key, value in updated_data.dict().items():
        setattr(staff, key, value)

    db.commit()
    db.refresh(staff)

    return staff


# ================= PATCH =================
@router.patch("/{staff_id}", response_model=StaffResponse)
def patch_staff(
    staff_id: int,
    updated_data: dict,
    user=Depends(admin_required),
    db: Session = Depends(get_db)
):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()

    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")

    for key, value in updated_data.items():
        if hasattr(staff, key):
            setattr(staff, key, value)

    db.commit()
    db.refresh(staff)

    return staff


# ================= DELETE =================
@router.delete("/{staff_id}")
def delete_staff(
    staff_id: int,
    user=Depends(admin_required),
    db: Session = Depends(get_db)
):
    staff = db.query(Staff).filter(Staff.id == staff_id).first()

    if not staff:
        raise HTTPException(status_code=404, detail="Staff not found")

    db.delete(staff)
    db.commit()

    return {"message": "Staff deleted successfully"}


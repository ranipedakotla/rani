from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.teacher import Teacher
from app.schemas.schemas import TeacherCreate, TeacherResponse
from app.dependencies import admin_required, get_current_user

router = APIRouter(prefix="/teachers", tags=["Teachers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/create", response_model=TeacherResponse)
def create_teacher(data: TeacherCreate, user=Depends(admin_required), db: Session = Depends(get_db)):
    obj = Teacher(**data.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/", response_model=list[TeacherResponse])
def get_teachers(user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Teacher).all()

# ================= GET ONE =================
@router.get("/{teacher_id}", response_model=TeacherResponse)
def get_teacher(
    teacher_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()

    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    return teacher


# ================= PUT =================
@router.put("/{teacher_id}", response_model=TeacherResponse)
def update_teacher(
    teacher_id: int,
    updated_data: TeacherCreate,
    user=Depends(admin_required),
    db: Session = Depends(get_db)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()

    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    for key, value in updated_data.dict().items():
        setattr(teacher, key, value)

    db.commit()
    db.refresh(teacher)

    return teacher


# ================= PATCH =================
@router.patch("/{teacher_id}", response_model=TeacherResponse)
def patch_teacher(
    teacher_id: int,
    updated_data: dict,
    user=Depends(admin_required),
    db: Session = Depends(get_db)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()

    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    for key, value in updated_data.items():
        if hasattr(teacher, key):
            setattr(teacher, key, value)

    db.commit()
    db.refresh(teacher)

    return teacher


# ================= DELETE =================
@router.delete("/{teacher_id}")
def delete_teacher(
    teacher_id: int,
    user=Depends(admin_required),
    db: Session = Depends(get_db)
):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()

    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    db.delete(teacher)
    db.commit()

    return {"message": "Teacher deleted successfully"}
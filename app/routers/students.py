from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.student import Student
from app.schemas.schemas import StudentCreate, StudentResponse
from app.dependencies import admin_required, get_current_user

router = APIRouter(prefix="/students", tags=["Students"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/create", response_model=StudentResponse)
def create_student(student: StudentCreate, user=Depends(admin_required), db: Session = Depends(get_db)):
    obj = Student(**student.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/", response_model=list[StudentResponse])
def get_students(user=Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Student).all()

# ================= READ ONE =================
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# ================= UPDATE (PUT - FULL UPDATE) =================
@router.put("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    updated_data: StudentCreate,
    user=Depends(admin_required),   # 🔐 ADMIN ONLY
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in updated_data.dict().items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student


# ================= PARTIAL UPDATE (PATCH) =================
@router.patch("/{student_id}", response_model=StudentResponse)
def patch_student(
    student_id: int,
    updated_data: dict,
    user=Depends(admin_required),   # 🔐 ADMIN ONLY
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in updated_data.items():
        if hasattr(student, key):
            setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student


# ================= DELETE =================
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    user=Depends(admin_required),   # 🔐 ADMIN ONLY
    db: Session = Depends(get_db)
):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}

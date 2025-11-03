from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud, schemas, models
from deps import get_db, teacher_required, student_required

router = APIRouter(prefix="/grades", tags=["Grades"])

@router.post("/", response_model=schemas.GradeResponse)
def give_grade(student_id: int, course_id: int, value: int,
            db: Session = Depends(get_db), teacher=Depends(teacher_required)):
    student = crud.get_user(db, student_id)
    course = crud.get_course(db, course_id)
    if not student or not course:
        raise HTTPException(status_code=404, detail="Student or course not found")
    return crud.create_grade(db, student_id, course_id, value)

@router.put("/{grade_id}", response_model=schemas.GradeResponse)
def update_grade(grade_id: int, value: int,
                db: Session = Depends(get_db), teacher=Depends(teacher_required)):
    grade = crud.get_grade(db, grade_id)
    if not grade:
        raise HTTPException(status_code=404, detail="Grade not found")
    grade.value = value
    db.commit()
    db.refresh(grade)
    return grade

@router.get("/my", response_model=list[schemas.GradeResponse])
def get_my_grades(current_user=Depends(student_required), db: Session = Depends(get_db)):
    return db.query(models.Grade).filter(models.Grade.student_id == current_user.id).all()

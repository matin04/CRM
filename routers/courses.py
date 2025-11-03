from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud, schemas
from deps import get_db, admin_required, get_current_user

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=schemas.CourseResponse)
def create_course(course_in: schemas.CourseCreate, db: Session = Depends(get_db), admin=Depends(admin_required)):
    return crud.create_course(db, course_in)

@router.get("/", response_model=list[schemas.CourseResponse])
def get_all_courses(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return crud.get_all_courses(db)

@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db), admin=Depends(admin_required)):
    course = crud.get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    db.delete(course)
    db.commit()
    return {"msg": "Course deleted"}


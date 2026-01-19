from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.schema import (SignupSchema,LoginSchema,LearningSchema,EvaluationSchema)
from services.sms import (
    signup_service,
    login_service,
    practice_question_service,
    learning_material_service,
    evaluation_service)
from fastapi import UploadFile, File, Form
router = APIRouter()

@router.post("/signup")
def signup(data: SignupSchema, db: Session = Depends(get_db)):
    return signup_service(data, db)

@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    return login_service(data, db)

@router.post("/learning")
def learning_material(data: LearningSchema):
    if not data.topic:
        return {"error": "Topic required"}
    content = learning_material_service(data)
    return {
        "topic": data.topic,
        "language": data.language,
        "content": content}

@router.post("/questions")
def questions(data: LearningSchema):
    qs = practice_question_service(data.topic, data.language)
    return {
        "topic": data.topic,
        "questions": qs}
@router.post("/evaluate")
def evaluate(
    file:UploadFile = File(...),
    language: str= Form(...)):
    content=file.file.read().decode("utf-8")
    result=evaluation_service(content, language)
    return {"result": result}



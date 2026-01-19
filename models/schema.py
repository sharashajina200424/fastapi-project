from pydantic import BaseModel

class SignupSchema(BaseModel):
    name: str
    email: str
    password: str

class LoginSchema(BaseModel):
    email: str
    password: str

class LearningSchema(BaseModel):
    topic: str
    language: str
    difficulty: str = "Easy"

class EvaluationSchema(BaseModel):
    topic: str
    user_answer: str
    language: str

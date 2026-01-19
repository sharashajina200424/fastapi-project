from fastapi import FastAPI
from database.db import Base, engine
from routes.sms import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Powered Learning Platform")

app.include_router(router)

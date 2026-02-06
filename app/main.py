from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post, user, auth, vote
from fastapi.middleware.cors import CORSMiddleware

# Create the database tables from sqlalchemy models
# Uncomment the below line if you want to create tables without alembic
# models.Base.metadata.create_all(bind=engine)
origins = ["*"]  # Allow all origins for CORS, you can specify your frontend URL here

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],)
app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return {"message": "success 2026"}
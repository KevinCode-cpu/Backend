
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models
from .Database_ORM import SessionLocal, engine
from .routers import posts, users, auth, vote
from .config import settings

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
# origins = ["https://www.google.com"]
origins = ["*"] # * means allow our hosting from any domain like google, bing, etc.
app.add_middleware(
    CORSMiddleware, # for making our api accessible from other domains or devices
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
async def read_root():
    return {"message": "Welcome to the ORM API"}

app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(vote.router)



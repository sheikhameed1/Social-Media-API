from fastapi import FastAPI 
from contextlib import asynccontextmanager
from .routers import post, user, auth, vote
from fastapi.middleware.cors import CORSMiddleware
from .database import pool

@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()
    pool.wait() 
    yield
    pool.close()


app = FastAPI(lifespan=lifespan)

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return {"message" : "Welcome to the COMPLETE SOCIAL MEDIA API application with posts and users"}




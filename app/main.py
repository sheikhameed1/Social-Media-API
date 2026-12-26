from fastapi import FastAPI, HTTPException, status, Response
from .schemas import PostCreate, PostUpdate, PostOut, UserCreate, UserOut
import psycopg
from psycopg.rows import dict_row
import os
from dotenv import load_dotenv

load_dotenv()
postgres_password = os.getenv("postgres_password")

app = FastAPI()

DB_URL = f"host=localhost port=5432 dbname=socialmedia user=postgres password={postgres_password}"

def get_conn():
    return psycopg.connect(DB_URL, row_factory= dict_row)

@app.get("/")
def root():
    return {"message" : "Hello World!"}

@app.get("/posts", response_model=list[PostOut])
def get_posts():
    with get_conn() as conn:
        return conn.execute("SELECT * FROM posts").fetchall()
    

@app.get("/posts/latest", response_model=PostOut)
def get_latest_post():
    with get_conn() as conn:
        post = conn.execute("SELECT * FROM posts ORDER BY created_at DESC LIMIT 1").fetchone()
    if post is None:
        raise HTTPException(status_code=404, detail="No recent posts found")
    return post

@app.get("/posts/{id}", response_model=PostOut)
def get_post_by_id(id : int):

    with get_conn() as conn:
        post = conn.execute("SELECT * FROM posts WHERE id= %s", (id,)).fetchone()
    if post is None:
        raise HTTPException(status_code=404, detail=f"Post with id {id} was not found")
    return post


@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post : PostCreate):
    with get_conn() as conn:
        return conn.execute("INSERT INTO posts (title, content, published) VALUES(%s, %s, %s) RETURNING*", (post.title, post.content, post.published)).fetchone()


@app.delete("/posts/{id}")
def delete_post(id : int):

    with get_conn() as conn:
        deleted = conn.execute("DELETE FROM posts WHERE id=%s RETURNING id",(id,)).fetchone()

    if deleted is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id : {id} is not found"
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/posts/{id}", response_model=PostOut)
def update_posts(id : int, post : PostUpdate):

    with get_conn() as conn:
        updated = conn.execute("UPDATE posts SET title=%s, content=%s, published=%s WHERE id=%s RETURNING*",(post.title, post.content, post.published, id)).fetchone()
    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id : {id} is not found"
        )
    return updated

@app.post("/users", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def create_user(user : UserCreate):

    with get_conn() as conn:
        return conn.execute("INSERT INTO users (email, password) VALUES(%s, %s) RETURNING *", (user.email, user.password)).fetchone()


from fastapi import HTTPException, status, APIRouter, Depends
from ..schemas import PostCreate, PostUpdate, PostOut
from ..utils import get_conn
from ..oauth2 import get_current_user
from typing import Optional

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/", response_model=list[PostOut])
def get_posts(current_user : dict = Depends(get_current_user), limit : int = 10, offset : int  = 0, search : Optional[str] = ""):
    
    with get_conn() as conn:
        return conn.execute("SELECT posts.*, COUNT(votes.post_id) as votes FROM posts LEFT JOIN votes ON posts.id = votes.post_id WHERE (title ILIKE %s OR content ILIKE %s) AND published= true GROUP BY posts.id LIMIT %s OFFSET %s",(f"%{search}%", f"%{search}%", limit, offset)).fetchall()
    

@router.get("/latest", response_model=PostOut)
def get_latest_post(current_user : dict = Depends(get_current_user)):
    with get_conn() as conn:
        post = conn.execute("SELECT posts.*, COUNT(votes.post_id) as votes FROM posts LEFT JOIN votes ON posts.id = votes.post_id GROUP BY posts.id ORDER BY created_at DESC LIMIT 1").fetchone()
    if post is None:
        raise HTTPException(status_code=404, detail="No recent posts found")
    return post

@router.get("/{id}", response_model=PostOut)
def get_post_by_id(id : int, current_user : dict = Depends(get_current_user)):

    with get_conn() as conn:
        post = conn.execute("SELECT posts.*, COUNT(votes.post_id) as votes FROM posts LEFT JOIN votes ON posts.id = votes.post_id WHERE id= %s GROUP BY posts.id", (id,)).fetchone()
    if post is None:
        raise HTTPException(status_code=404, detail=f"Post with id {id} was not found")
    return post


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_post(post : PostCreate, current_user : dict = Depends(get_current_user)):
    with get_conn() as conn:
        return conn.execute("INSERT INTO posts (title, content, published, user_id) VALUES(%s, %s, %s, %s) RETURNING*", (post.title, post.content, post.published, current_user["id"])).fetchone()


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int, current_user : dict = Depends(get_current_user)):

    with get_conn() as conn:
        post_user_id = conn.execute("SELECT user_id FROM posts WHERE id= %s", (id,)).fetchone()

        if post_user_id is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"post with id : {id} is not found"
            )
        
        if post_user_id["user_id"] != current_user["id"]:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")

        conn.execute("DELETE FROM posts WHERE id= %s",(id,))



@router.put("/{id}", response_model=PostOut)
def update_posts(id : int, post : PostUpdate, current_user : dict = Depends(get_current_user)):

    with get_conn() as conn:
        post_user_id = conn.execute("SELECT user_id FROM posts WHERE id= %s", (id,)).fetchone()
        
        if post_user_id is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"post with id : {id} is not found"
            )
                
        if post_user_id["user_id"] != current_user["id"]:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
        
        return conn.execute("UPDATE posts SET title=%s, content=%s, published=%s WHERE id=%s RETURNING*",(post.title, post.content, post.published, id)).fetchone()
    
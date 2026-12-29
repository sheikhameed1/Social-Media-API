from fastapi import HTTPException, status, APIRouter
from ..schemas import UserCreate, UserOut
from ..utils import hash_password, DB

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def create_user(conn : DB, user : UserCreate):

    user.password = hash_password(user.password)

    return conn.execute("INSERT INTO users (email, password) VALUES(%s, %s) RETURNING *", (user.email, user.password)).fetchone()

@router.get("/{id}", response_model=UserOut)
def get_user_profile(conn : DB, id : int):

    profile = conn.execute("SELECT * FROM users WHERE id= %s", (id,)).fetchone()
    if profile is None:
        raise HTTPException(status_code=404, detail=f"User with pofile id {id} was not found")
    return profile
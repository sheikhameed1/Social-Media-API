from fastapi import HTTPException, status, APIRouter
from ..schemas import UserCreate, UserOut
from ..utils import hash_password, get_conn

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def create_user(user : UserCreate):

    user.password = hash_password(user.password)

    with get_conn() as conn:
        return conn.execute("INSERT INTO users (email, password) VALUES(%s, %s) RETURNING *", (user.email, user.password)).fetchone()

@router.get("/{id}", response_model=UserOut)
def get_user_profile(id : int):

    with get_conn() as conn:
        profile = conn.execute("SELECT * FROM users WHERE id= %s", (id,)).fetchone()
    if profile is None:
        raise HTTPException(status_code=404, detail=f"User with pofile id {id} was not found")
    return profile
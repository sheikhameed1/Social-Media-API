from fastapi import HTTPException, status, APIRouter, Depends, Response
from ..schemas import Vote
from ..utils import get_conn
from ..oauth2 import get_current_user
from psycopg import errors

router = APIRouter(
    prefix="/vote",
    tags=["Vote"]
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def vote_post(vote: Vote, current_user: dict = Depends(get_current_user)):
    params = (current_user["id"], vote.post_id)

    with get_conn() as conn:
        if vote.dir == 1:
            try:
                row = conn.execute(
                    """
                    INSERT INTO votes (user_id, post_id)
                    VALUES (%s, %s)
                    ON CONFLICT (user_id, post_id) DO NOTHING
                    RETURNING post_id
                    """,
                    params,
                ).fetchone()
            except errors.ForeignKeyViolation:
                raise HTTPException(status.HTTP_404_NOT_FOUND, "Post not found")

            if row is None:
                raise HTTPException(status.HTTP_409_CONFLICT, "Already voted on this post")

            return Response(status_code=status.HTTP_201_CREATED)

        row = conn.execute(
            "DELETE FROM votes WHERE user_id = %s AND post_id = %s RETURNING post_id",
            params,
        ).fetchone()

        if row is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "Vote does not exist")

        return Response(status_code=status.HTTP_204_NO_CONTENT)
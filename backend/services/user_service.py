from sqlalchemy import select
from sqlalchemy.orm import Session

from models.user import User


def get_user_by_auth_subject(
    db: Session,
    auth_subject: str,
) -> User | None:
    statement = select(User).where(
        User.auth_subject == auth_subject
    )

    return db.scalar(statement)
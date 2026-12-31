from sqlalchemy import select
from sqlalchemy.orm import Session

from models.user import User

from schemas.user import UserProfileInput


def get_user_by_auth_subject(
    db: Session,
    auth_subject: str,
) -> User | None:
    statement = select(User).where(
        User.auth_subject == auth_subject
    )

    return db.scalar(statement)


#SQLAlchemyのUserオブジェクトを作成
def create_user(
    db: Session,
    auth_subject: str,
    profile: UserProfileInput,
) -> User:
    user = User(
        auth_subject=auth_subject,
        **profile.model_dump(),
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    except Exception:
        db.rollback()
        raise
    
    
# ユーザー情報を更新する関数    
def update_user(
    db: Session,
    user: User,
    profile: UserProfileInput,
) -> User:
    new_data = profile.model_dump()

    # 分析結果に影響する項目が変更されたか確認
    analysis_fields = [
        "target_weight_kg",
        "contest_date",
        "tracking_started_date",
    ]

    analysis_changed = any(
        getattr(user, field) != new_data[field]
        for field in analysis_fields
    )

    # プロフィール情報を更新
    for field, value in new_data.items():
        setattr(user, field, value)

    # 分析に影響する変更があった場合のみバージョンを増やす
    if analysis_changed:
        user.data_version += 1

    try:
        db.commit()
        db.refresh(user)
        return user

    except Exception:
        db.rollback()
        raise
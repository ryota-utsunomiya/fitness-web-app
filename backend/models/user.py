
import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    Enum,
    Integer,
    Numeric,
    String,
    text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from database import Base


class User(Base):
    __tablename__ = "users"

    # 主キー
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    # Auth0のユーザー識別子
    auth_subject: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
    )

    # 名前
    name: Mapped[str] = mapped_column(
        String(80),
        nullable=False,
    )

    # 身長
    height_cm: Mapped[Decimal] = mapped_column(
        Numeric(4, 1),
        nullable=False,
    )

    # 性別
    gender: Mapped[str | None] = mapped_column(
        Enum(
            "MALE",
            "FEMALE",
            "NON_BINARY",
            "OTHER",
            "PREFER_NOT_TO_SAY",
            name="gender_enum",
        ),
        nullable=True,
    )

    # 目標体重
    target_weight_kg: Mapped[Decimal] = mapped_column(
        Numeric(5, 1),
        nullable=False,
    )

    # 大会日
    contest_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True,
    )

    # タイムゾーン
    timezone: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        server_default=text("'Asia/Tokyo'"),
    )

    # 減量開始日
    tracking_started_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    # データ変更バージョン
    data_version: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text("0"),
    )

    # 作成日時
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
    )

    # 更新日時
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP"),
    )

    # DB制約
    __table_args__ = (
        CheckConstraint(
            "height_cm >= 50.0 AND height_cm <= 250.0",
            name="ck_users_height_range",
        ),
        CheckConstraint(
            "target_weight_kg >= 20.0 AND target_weight_kg <= 400.0",
            name="ck_users_target_weight_range",
        ),
        CheckConstraint(
            "data_version >= 0",
            name="ck_users_data_version_nonnegative",
        ),
        CheckConstraint(
            "contest_date IS NULL OR contest_date >= tracking_started_date",
            name="ck_users_contest_date_after_tracking_start",
        ),
        CheckConstraint(
            "char_length(name) >= 1",
            name="ck_users_name_not_empty",
        ),
    )

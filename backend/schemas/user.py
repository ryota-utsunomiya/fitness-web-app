
from datetime import date, datetime
from decimal import Decimal
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator


# 性別として許可する値
Gender = Literal[
    "MALE",
    "FEMALE",
    "NON_BINARY",
    "OTHER",
    "PREFER_NOT_TO_SAY",
]


# プロフィール登録・更新時の入力データ
class UserProfileInput(BaseModel):
    name: str = Field(min_length=1, max_length=80)

    height_cm: Decimal = Field(
        ge=50.0,
        le=250.0,
        decimal_places=1,
    )

    gender: Gender | None = None

    target_weight_kg: Decimal = Field(
        ge=20.0,
        le=400.0,
        decimal_places=1,
    )

    contest_date: date | None = None

    tracking_started_date: date

    # 大会日は減量開始日より前にできない
    @model_validator(mode="after")
    def validate_contest_date(self):
        if (
            self.contest_date is not None
            and self.contest_date < self.tracking_started_date
        ):
            raise ValueError(
                "大会日は減量開始日以降に設定してください"
            )

        return self


# APIから返すユーザー情報
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: UUID
    name: str
    height_cm: Decimal
    gender: Gender | None
    target_weight_kg: Decimal
    contest_date: date | None
    timezone: str
    tracking_started_date: date
    data_version: int
    created_at: datetime
    updated_at: datetime

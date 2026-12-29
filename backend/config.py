from pydantic_settings import BaseSettings, SettingsConfigDict

#環境ファイルに書かれた設定情報をpythonから使えるようにする
class Settings(BaseSettings):
    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


settings = Settings()
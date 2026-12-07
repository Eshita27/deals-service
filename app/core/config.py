import os
from pydantic_settings import BaseSettings, SettingsConfigDict
import hvac


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    APP_NAME: str = "Polyglot Commerce - Deals API"
    PORT: int = 8082
    MONGO_URI: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "deals_db"
    GLOBAL_OVERRIDE_SECRET: str = "local_development_fallback_secret"
    VAULT_ADDR: str = "http://localhost:8200"
    VAULT_TOKEN: str = ""

    def load_secrets_from_vault(self):
        if not self.VAULT_TOKEN:
            print("[VAULT] VAULT_TOKEN is missing. Using local fallback values.")
            return

        try:
            client = hvac.Client(
                url=self.VAULT_ADDR,
                token=self.VAULT_TOKEN,
            )

            if not client.is_authenticated():
                print("[VAULT] Authentication failed. Using local fallback values.")
                return

            vault_response = client.secrets.kv.v2.read_secret_version(
                path="deals-api/config",
                mount_point="secret",
            )

            secrets = vault_response["data"]["data"]

            self.MONGO_URI = secrets.get("MONGO_URI", self.MONGO_URI)
            self.DATABASE_NAME = secrets.get(
                "DATABASE_NAME",
                self.DATABASE_NAME,
            )
            self.GLOBAL_OVERRIDE_SECRET = secrets.get(
                "GLOBAL_OVERRIDE_SECRET",
                self.GLOBAL_OVERRIDE_SECRET,
            )

            print("[VAULT] Successfully bootstrapped configuration.")

        except Exception as error:
            print(
                f"[VAULT] Could not connect to Vault. "
                f"Using fallback values: {error}"
            )


settings = Settings()
settings.load_secrets_from_vault()
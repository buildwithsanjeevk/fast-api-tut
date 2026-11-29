import tempfile
import unittest
from pathlib import Path

from pydantic import ValidationError

from config import LOCAL_DATABASE_URL, Settings


class SettingsTests(unittest.TestCase):
    def test_loads_values_from_env_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            env_file = Path(directory) / ".env"
            env_file.write_text(
                "APP_ENV=production\n"
                "DATABASE_URL=postgresql+psycopg://user:password@db.example/app\n"
                "SQL_ECHO=true\n"
                "CORS_ALLOWED_ORIGINS=https://example.com, https://admin.example.com\n",
                encoding="utf-8",
            )

            settings = Settings(_env_file=env_file)

        self.assertEqual(settings.app_env, "production")
        self.assertEqual(settings.sql_echo, True)
        self.assertEqual(
            settings.cors_origins,
            ["https://example.com", "https://admin.example.com"],
        )

    def test_production_requires_database_url(self) -> None:
        with self.assertRaises(ValidationError):
            Settings(_env_file=None, app_env="production")

    def test_development_uses_local_database_default(self) -> None:
        settings = Settings(_env_file=None)

        self.assertEqual(settings.resolved_database_url, LOCAL_DATABASE_URL)


if __name__ == "__main__":
    unittest.main()

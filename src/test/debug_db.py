from src.config import settings, get_db_url

print("🔍 Database connection details:")
print(f"   DB_HOST: {settings.DB_HOST}")
print(f"   DB_PORT: {settings.DB_PORT}")
print(f"   DB_NAME: {settings.DB_NAME}")
print(f"   DB_USER: {settings.DB_USER}")
print(f"   DB_PASSWORD: {'*' * len(settings.DB_PASSWORD)}")
print(f"   Full URL: {get_db_url()}")
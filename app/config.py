import os

class Config:
    # ----------------------------
    # App Config (ConfigMap)
    # ----------------------------
    APP_NAME = os.getenv("APP_NAME", "Three Tier Demo App")
    APP_ENV = os.getenv("APP_ENV", "dev")
    APP_PORT = int(os.getenv("APP_PORT", 5000))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # ----------------------------
    # Database Config (Secret)
    # ----------------------------
    DB_HOST = os.getenv("DB_HOST", "mysql")
    DB_PORT = int(os.getenv("DB_PORT", 3306))
    DB_NAME = os.getenv("DB_NAME", "demo_db")
    DB_USER = os.getenv("DB_USER", "demo_user")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "demo_pass")

    # ----------------------------
    # PVC Paths
    # ----------------------------
    UPLOAD_PATH = os.getenv("UPLOAD_PATH", "/data/uploads")
    LOG_PATH = os.getenv("LOG_PATH", "/data/logs")

import os

# CODE SMELL: hardcoded fallback credentials instead of failing fast when env vars are missing
DATABASE_URL: str = os.getenv(
    "DATABASE_URL",
    "postgresql://shopuser:shoppassword@localhost:5432/shopdb"  # SECURITY: hardcoded credentials
)

# SECURITY: secret key hardcoded with a weak default
SECRET_KEY: str = os.getenv("SECRET_KEY", "minha_senha_super_secreta_123")

# SECURITY: admin password hardcoded
ADMIN_PASSWORD: str = os.getenv("ADMIN_PASSWORD", "admin123")

# CODE SMELL: magic numbers scattered in config instead of typed settings class
MAX_PRICE_WARNING = 1000
PAGE_SIZE = 20


from app.config import ADMIN_USERNAME, ADMIN_PASSWORD_HASH

# Manually configured admin user
users = {
    ADMIN_USERNAME: {
        "username": ADMIN_USERNAME,
        "hashed_password": ADMIN_PASSWORD_HASH
    }
}

from app.database import db
from app.models.user import User


def create_user(username: str):
    # INTENTIONAL BUG:
    # User.username was removed from the model, but this route still uses it.
    user = db.query(User).first()

    return {
        "id": user.id,
        "email": user.email,
        "name": user.name,
    }

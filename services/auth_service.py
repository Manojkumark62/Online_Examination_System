from sqlalchemy.orm import Session
from models.users import User
from models.roles import Role
from utils.hashing import hash_password, verify_password
from utils.auth import create_access_token


def register_user(db: Session, email: str, password: str, role_id: int | None = None, role_name: str | None = None):
    if role_name is not None:
        role = db.query(Role).filter(Role.name == role_name).first()
        if not role:
            raise ValueError(f"Role '{role_name}' does not exist")
        role_id = role.id

    if role_id is None:
        raise ValueError("A valid role_id or role_name is required to register a user")

    user = User(email=email, password=hash_password(password), role_id=role_id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def login_user(db: Session, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.password):
        return None
    token = create_access_token(data={"sub": user.email, "role": user.role.name})
    return {"access_token": token, "token_type": "Bearer"}
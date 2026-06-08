from sqlalchemy.orm import Session
from models.users import User
from models.roles import Role

def assign_role(db: Session, email: str, role_name: str):
    user = db.query(User).filter(User.email == email).first()
    role = db.query(Role).filter(Role.name == role_name).first()
    if user and role:
        user.role_id = role.id
        db.commit()
        db.refresh(user)
        return user
    return None

def get_role(db: Session, email: str):
    user = db.query(User).filter(User.email == email).first()
    return user.role.name if user else None
from fastapi import Depends, HTTPException, status
from utils.auth import get_current_user

def require_role(required_roles: list[str]):
    def checker(user: dict = Depends(get_current_user)):
        user_role = user.get("role")
        if user_role is None or user_role not in required_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Forbidden: requires role {required_roles}"
            )
        return user
    return checker
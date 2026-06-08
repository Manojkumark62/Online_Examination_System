"""Router for role assignment and management."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.roles import RoleAssignRequest, RoleResponse
from services.roles_service import assign_role, get_role
from database import get_db
from dependencies.roles import require_role

router = APIRouter(prefix="/roles", tags=["Roles"])


@router.post("/assign", response_model=RoleResponse)
def assign(request: RoleAssignRequest, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Assign a role to a user (Admin only)."""
    assigned = assign_role(db, request.email, request.role)
    if not assigned:
        raise HTTPException(status_code=404, detail="User or role not found")
    return {"email": assigned.email, "role": assigned.role.name}


@router.get("/{email}", response_model=RoleResponse)
def get(email: str, db: Session = Depends(get_db), user=Depends(require_role(["ADMIN"]))):
    """Get user role (Admin only)."""
    role = get_role(db, email)
    if not role:
        raise HTTPException(status_code=404, detail="User not found")
    return {"email": email, "role": role}

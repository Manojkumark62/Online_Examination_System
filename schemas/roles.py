from pydantic import BaseModel, EmailStr

class RoleAssignRequest(BaseModel):
    email: EmailStr
    role: str

class RoleResponse(BaseModel):
    email: EmailStr
    role: str
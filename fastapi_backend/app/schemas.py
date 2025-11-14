from pydantic import BaseModel, EmailStr
from typing import Optional

# ---- Requests ----
class PatientSignupRequest(BaseModel):
    name: str
    emailid: EmailStr
    passwd: str
    role: Optional[str] = "patient"

class PatientLoginRequest(BaseModel):
    emailid: EmailStr
    passwd: str

class SuperadminLoginRequest(BaseModel):
    email: EmailStr
    passwd: str

# ---- Responses ----
class PatientOut(BaseModel):
    id: int
    name: str
    emailid: EmailStr
    role: str

    class Config:
           from_attributes = True

class LoginResponse(BaseModel):
    status: str
    message: str
    role: Optional[str] = None
    patient: Optional[PatientOut] = None

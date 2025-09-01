from pydantic import BaseModel, EmailStr
from typing  import List

class EmailSchema(BaseModel):
    email: List[EmailStr]
    
class OTPSchema(BaseModel):
    phone_number: str
    
from module5_API.senior.models.base_model import BaseModel



class LoginUserRequest(BaseModel):
    username: str
    password: str

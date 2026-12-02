from module5_API.senior.models.base_model import BaseModel


class DepositAccountResponse(BaseModel):
    id: int
    balance: float
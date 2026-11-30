from module5_API.senior.models.base_model import BaseModel


class DepositAccountRequest(BaseModel):
    accountId: int
    amount: float
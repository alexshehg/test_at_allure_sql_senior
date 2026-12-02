from module5_API.senior.models.base_model import BaseModel


class CreditGetRequest(BaseModel):
    accountId: int
    amount: float
    termMonths: int
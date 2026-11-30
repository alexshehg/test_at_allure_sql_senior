from module5_API.senior.models.base_model import BaseModel


class CreditRepayResponse(BaseModel):
    creditId: int
    amountDeposited: float
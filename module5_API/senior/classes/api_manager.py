from module5_API.senior.steps.admin_steps import AdminSteps
from module5_API.senior.steps.user_steps import UserSteps
from typing import List, Any

class ApiManager:
    def __init__(self, created_obj: List[Any]):
        self.admin_steps = AdminSteps(created_obj)
        self.user_steps = UserSteps(created_obj)


from typing import Optional

from pydantic import BaseModel


class UserAnswer(BaseModel):
    id: Optional[int] = None
    user_id: int
    question_id: int
    option_number: int

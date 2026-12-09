from pydantic import BaseModel


class UserAnswersCountResponse(BaseModel):
    user_id: int
    answered_questions_count: int

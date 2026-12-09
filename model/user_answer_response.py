from pydantic import BaseModel


class UserAnswerResponse(BaseModel):
    answer_id: int
    question_id: int
    question_title: str
    option_number: int
    option_text: str

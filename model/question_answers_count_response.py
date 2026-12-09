from pydantic import BaseModel


class QuestionAnswersCountResponse(BaseModel):
    question_id: int
    answers_count: int

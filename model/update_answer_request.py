from pydantic import BaseModel


class UpdateAnswerRequest(BaseModel):
    option_number: int

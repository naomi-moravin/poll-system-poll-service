from pydantic import BaseModel


class OptionStatistics(BaseModel):
    option_number: int
    option_text: str
    users_count: int

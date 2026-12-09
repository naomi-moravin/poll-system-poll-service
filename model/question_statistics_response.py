from typing import List

from pydantic import BaseModel

from model.option_statistics import OptionStatistics


class QuestionStatisticsResponse(BaseModel):
    question_id: int
    title: str
    options: List[OptionStatistics]

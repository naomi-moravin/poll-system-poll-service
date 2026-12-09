from typing import Optional, List

from pydantic import BaseModel


class Question(BaseModel):
    id: Optional[int] = None
    title: str
    first_option: str
    second_option: str
    third_option: str
    fourth_option: str

    def get_options(self) -> List[str]:
        return [self.first_option, self.second_option, self.third_option, self.fourth_option]

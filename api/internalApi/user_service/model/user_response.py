from typing import Optional

from pydantic import BaseModel


class UserResponse(BaseModel):
    id: Optional[int] = None
    first_name: str
    last_name: str
    is_registered: bool

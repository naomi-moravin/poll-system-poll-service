from typing import Optional

import httpx

from api.internalApi.user_service.model.user_response import UserResponse
from repository.database import config


async def get_user_by_id(user_id: int) -> Optional[UserResponse]:
    url = f"{config.USER_SERVICE_BASE_URL}/user/{user_id}"
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url)
            response.raise_for_status()

            data = response.json()

            user = UserResponse(
                id=data.get('id'),
                first_name=data.get('first_name'),
                last_name=data.get('last_name'),
                is_registered=data.get('is_registered')
            )
            return user

        except httpx.HTTPStatusError as exc:
            print(f"No user found with id: {user_id}")
            return None

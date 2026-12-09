from fastapi import APIRouter
from starlette import status

from model.update_answer_request import UpdateAnswerRequest
from model.user_answer import UserAnswer
from service import user_answer_service

router = APIRouter(
    prefix="/answer",
    tags=["answer"]
)


@router.post("/", response_model=UserAnswer, status_code=status.HTTP_201_CREATED)
async def answer_question(user_answer: UserAnswer):
    return await user_answer_service.answer_question(user_answer)


@router.put("/{answer_id}", response_model=UserAnswer)
async def update_answer(answer_id: int, update_answer_request: UpdateAnswerRequest):
    return await user_answer_service.update_answer(answer_id, update_answer_request)


@router.delete("/{answer_id}")
async def delete_answer(answer_id: int):
    await user_answer_service.delete_by_id(answer_id)
    return {"message": f"Answer with id: {answer_id} deleted successfully"}


# Called by the user service when a user is deleted
@router.delete("/user/{user_id}")
async def delete_user_answers(user_id: int):
    await user_answer_service.delete_by_user_id(user_id)
    return {"message": f"All answers of user with id: {user_id} deleted successfully"}

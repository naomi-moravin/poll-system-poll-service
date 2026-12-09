from typing import List

from fastapi import APIRouter, HTTPException
from starlette import status

from model.question import Question
from service import question_service

router = APIRouter(
    prefix="/question",
    tags=["question"]
)


@router.get("/", response_model=List[Question])
async def get_questions():
    return await question_service.get_all()


@router.get("/{question_id}", response_model=Question)
async def get_question(question_id: int):
    question = await question_service.get_by_id(question_id)
    if not question:
        raise HTTPException(status_code=404, detail=f"Question with id: {question_id} not found")
    return question


@router.post("/", response_model=Question, status_code=status.HTTP_201_CREATED)
async def create_question(question: Question):
    return await question_service.create_question(question)


@router.put("/{question_id}", response_model=Question)
async def update_question(question_id: int, question: Question):
    return await question_service.update_question(question_id, question)


@router.delete("/{question_id}")
async def delete_question(question_id: int):
    await question_service.delete_by_id(question_id)
    return {"message": f"Question with id: {question_id} deleted successfully"}

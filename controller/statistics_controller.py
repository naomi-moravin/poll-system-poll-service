from typing import List

from fastapi import APIRouter

from model.question_answers_count_response import QuestionAnswersCountResponse
from model.question_statistics_response import QuestionStatisticsResponse
from model.user_answer_response import UserAnswerResponse
from model.user_answers_count_response import UserAnswersCountResponse
from service import statistics_service

router = APIRouter(
    prefix="/statistics",
    tags=["statistics"]
)


@router.get("/question/{question_id}/options", response_model=QuestionStatisticsResponse)
async def get_question_options_statistics(question_id: int):
    return await statistics_service.get_question_statistics(question_id)


@router.get("/question/{question_id}/answers_count", response_model=QuestionAnswersCountResponse)
async def get_question_answers_count(question_id: int):
    return await statistics_service.get_question_answers_count(question_id)


@router.get("/user/{user_id}/answers", response_model=List[UserAnswerResponse])
async def get_user_answers(user_id: int):
    return await statistics_service.get_user_answers(user_id)


@router.get("/user/{user_id}/answers_count", response_model=UserAnswersCountResponse)
async def get_user_answers_count(user_id: int):
    return await statistics_service.get_user_answers_count(user_id)


@router.get("/questions", response_model=List[QuestionStatisticsResponse])
async def get_all_questions_statistics():
    return await statistics_service.get_all_questions_statistics()

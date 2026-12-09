from typing import List

from api.internalApi.user_service import user_service_api
from exceptions.exception import question_not_found_exception, user_not_found_exception
from model.option_statistics import OptionStatistics
from model.question import Question
from model.question_answers_count_response import QuestionAnswersCountResponse
from model.question_statistics_response import QuestionStatisticsResponse
from model.user_answer_response import UserAnswerResponse
from model.user_answers_count_response import UserAnswersCountResponse
from repository import question_repository, user_answer_repository


async def build_question_statistics(question: Question) -> QuestionStatisticsResponse:
    options_count = await user_answer_repository.count_options_by_question_id(question.id)

    options = []
    for index, option_text in enumerate(question.get_options()):
        option_number = index + 1
        options.append(OptionStatistics(
            option_number=option_number,
            option_text=option_text,
            users_count=options_count.get(option_number, 0)
        ))

    return QuestionStatisticsResponse(question_id=question.id, title=question.title, options=options)


async def get_question_statistics(question_id: int) -> QuestionStatisticsResponse:
    question = await question_repository.get_by_id(question_id)
    if question is None:
        raise question_not_found_exception(question_id)

    return await build_question_statistics(question)


async def get_question_answers_count(question_id: int) -> QuestionAnswersCountResponse:
    question = await question_repository.get_by_id(question_id)
    if question is None:
        raise question_not_found_exception(question_id)

    answers_count = await user_answer_repository.count_by_question_id(question_id)
    return QuestionAnswersCountResponse(question_id=question_id, answers_count=answers_count)


async def get_user_answers(user_id: int) -> List[UserAnswerResponse]:
    user = await user_service_api.get_user_by_id(user_id)
    if user is None:
        raise user_not_found_exception(user_id)

    user_answers = await user_answer_repository.get_by_user_id(user_id)

    response_list = []
    for user_answer in user_answers:
        question = await question_repository.get_by_id(user_answer.question_id)
        response_list.append(UserAnswerResponse(
            answer_id=user_answer.id,
            question_id=question.id,
            question_title=question.title,
            option_number=user_answer.option_number,
            option_text=question.get_options()[user_answer.option_number - 1]
        ))
    return response_list


async def get_user_answers_count(user_id: int) -> UserAnswersCountResponse:
    user = await user_service_api.get_user_by_id(user_id)
    if user is None:
        raise user_not_found_exception(user_id)

    answers_count = await user_answer_repository.count_by_user_id(user_id)
    return UserAnswersCountResponse(user_id=user_id, answered_questions_count=answers_count)


async def get_all_questions_statistics() -> List[QuestionStatisticsResponse]:
    questions = await question_repository.get_all()
    return [await build_question_statistics(question) for question in questions]

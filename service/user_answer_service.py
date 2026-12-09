from api.internalApi.user_service import user_service_api
from exceptions.exception import user_not_found_exception, user_not_registered_exception, \
    question_not_found_exception, invalid_option_exception, already_answered_exception, answer_not_found_exception
from model.update_answer_request import UpdateAnswerRequest
from model.user_answer import UserAnswer
from repository import user_answer_repository, question_repository


async def validate_registered_user(user_id: int):
    user = await user_service_api.get_user_by_id(user_id)
    if user is None:
        raise user_not_found_exception(user_id)
    if not user.is_registered:
        raise user_not_registered_exception(user_id)


def validate_option_number(option_number: int):
    if option_number < 1 or option_number > 4:
        raise invalid_option_exception()


async def answer_question(user_answer: UserAnswer) -> UserAnswer:
    await validate_registered_user(user_answer.user_id)

    question = await question_repository.get_by_id(user_answer.question_id)
    if question is None:
        raise question_not_found_exception(user_answer.question_id)

    validate_option_number(user_answer.option_number)

    # User can answer each question only once
    existing_answer = await user_answer_repository.get_by_user_id_and_question_id(user_answer.user_id,
                                                                                  user_answer.question_id)
    if existing_answer is not None:
        raise already_answered_exception(user_answer.user_id, user_answer.question_id)

    answer_id = await user_answer_repository.create_answer(user_answer)
    return await user_answer_repository.get_by_id(answer_id)


async def update_answer(answer_id: int, update_answer_request: UpdateAnswerRequest) -> UserAnswer:
    existing_answer = await user_answer_repository.get_by_id(answer_id)
    if existing_answer is None:
        raise answer_not_found_exception(answer_id)

    await validate_registered_user(existing_answer.user_id)
    validate_option_number(update_answer_request.option_number)

    await user_answer_repository.update_answer(answer_id, update_answer_request.option_number)
    return await user_answer_repository.get_by_id(answer_id)


async def delete_by_id(answer_id: int):
    existing_answer = await user_answer_repository.get_by_id(answer_id)
    if existing_answer is None:
        raise answer_not_found_exception(answer_id)

    await user_answer_repository.delete_by_id(answer_id)


async def delete_by_user_id(user_id: int):
    await user_answer_repository.delete_by_user_id(user_id)

from fastapi import HTTPException
from starlette import status


def question_not_found_exception(question_id: int):
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Question with id: {question_id} not found"
    )


def question_has_answers_exception(question_id: int):
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=f"Can't update question with id: {question_id}, users already answered this question"
    )


def answer_not_found_exception(answer_id: int):
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Answer with id: {answer_id} not found"
    )


def user_not_found_exception(user_id: int):
    return HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User with id: {user_id} not found"
    )


def user_not_registered_exception(user_id: int):
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=f"User with id: {user_id} is not registered, only registered users can answer questions"
    )


def invalid_option_exception():
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Option number must be between 1 and 4"
    )


def already_answered_exception(user_id: int, question_id: int):
    return HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=f"User with id: {user_id} already answered question with id: {question_id}, use the update answer endpoint"
    )

from typing import List, Optional

from exceptions.exception import question_not_found_exception, question_has_answers_exception
from model.question import Question
from repository import question_repository, user_answer_repository


async def get_by_id(question_id: int) -> Optional[Question]:
    return await question_repository.get_by_id(question_id)


async def get_all() -> List[Question]:
    return await question_repository.get_all()


async def create_question(question: Question) -> Question:
    question_id = await question_repository.create_question(question)
    return await question_repository.get_by_id(question_id)


async def update_question(question_id: int, question: Question) -> Question:
    existing_question = await question_repository.get_by_id(question_id)
    if existing_question is None:
        raise question_not_found_exception(question_id)

    # Question can't be updated if users already answered it
    answers_count = await user_answer_repository.count_by_question_id(question_id)
    if answers_count > 0:
        raise question_has_answers_exception(question_id)

    await question_repository.update_question(question_id, question)
    return await question_repository.get_by_id(question_id)


async def delete_by_id(question_id: int):
    existing_question = await question_repository.get_by_id(question_id)
    if existing_question is None:
        raise question_not_found_exception(question_id)

    # Delete the users answers first, then the question
    await user_answer_repository.delete_by_question_id(question_id)
    await question_repository.delete_by_id(question_id)

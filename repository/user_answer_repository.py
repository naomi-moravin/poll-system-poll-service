from typing import Optional

from model.user_answer import UserAnswer
from .database import database

TABLE_NAME = "user_answer"


async def get_by_id(answer_id: int) -> Optional[UserAnswer]:
    query = f"SELECT * FROM {TABLE_NAME} WHERE id=:answer_id"
    result = await database.fetch_one(query, values={"answer_id": answer_id})
    if result:
        return UserAnswer(**result)
    else:
        return None


async def get_by_user_id_and_question_id(user_id: int, question_id: int) -> Optional[UserAnswer]:
    query = f"SELECT * FROM {TABLE_NAME} WHERE user_id=:user_id AND question_id=:question_id"
    result = await database.fetch_one(query, values={"user_id": user_id, "question_id": question_id})
    if result:
        return UserAnswer(**result)
    else:
        return None


async def get_by_user_id(user_id: int) -> list[UserAnswer]:
    query = f"SELECT * FROM {TABLE_NAME} WHERE user_id=:user_id"
    results = await database.fetch_all(query, values={"user_id": user_id})
    return [UserAnswer(**result) for result in results]


async def create_answer(user_answer: UserAnswer) -> int:
    query = f"""
        INSERT INTO {TABLE_NAME} (user_id, question_id, option_number)
        VALUES (:user_id, :question_id, :option_number)
    """
    values = {"user_id": user_answer.user_id, "question_id": user_answer.question_id,
              "option_number": user_answer.option_number}

    async with database.transaction():
        await database.execute(query, values)
        last_record_id = await database.fetch_one("SELECT LAST_INSERT_ID()")

    return last_record_id[0]


async def update_answer(answer_id: int, option_number: int):
    query = f"UPDATE {TABLE_NAME} SET option_number = :option_number WHERE id = :answer_id"
    await database.execute(query, values={"answer_id": answer_id, "option_number": option_number})


async def delete_by_id(answer_id: int):
    query = f"DELETE FROM {TABLE_NAME} WHERE id=:answer_id"
    await database.execute(query, values={"answer_id": answer_id})


async def delete_by_user_id(user_id: int):
    query = f"DELETE FROM {TABLE_NAME} WHERE user_id=:user_id"
    await database.execute(query, values={"user_id": user_id})


async def delete_by_question_id(question_id: int):
    query = f"DELETE FROM {TABLE_NAME} WHERE question_id=:question_id"
    await database.execute(query, values={"question_id": question_id})


async def count_by_question_id(question_id: int) -> int:
    query = f"SELECT COUNT(*) FROM {TABLE_NAME} WHERE question_id=:question_id"
    result = await database.fetch_one(query, values={"question_id": question_id})
    return result[0]


async def count_by_user_id(user_id: int) -> int:
    query = f"SELECT COUNT(*) FROM {TABLE_NAME} WHERE user_id=:user_id"
    result = await database.fetch_one(query, values={"user_id": user_id})
    return result[0]


async def count_options_by_question_id(question_id: int) -> dict:
    # Returns {option_number: users_count}, options that nobody chose will not be in the dict
    query = f"""
        SELECT option_number, COUNT(*) AS users_count
        FROM {TABLE_NAME}
        WHERE question_id=:question_id
        GROUP BY option_number
    """
    results = await database.fetch_all(query, values={"question_id": question_id})
    return {result["option_number"]: result["users_count"] for result in results}

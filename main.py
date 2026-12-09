from fastapi import FastAPI

from repository.database import database
from controller.question_controller import router as question_router
from controller.user_answer_controller import router as user_answer_router
from controller.statistics_controller import router as statistics_router

app = FastAPI()


@app.on_event("startup")
async def startup():
    await database.connect()


@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


app.include_router(question_router)
app.include_router(user_answer_router)
app.include_router(statistics_router)

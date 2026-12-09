# Poll Service - Poll System

Poll service of the poll system project. Responsible for saving the poll questions and the users answers,
and for the statistics about the answers.
Works together with the user service (separate repository).

## Stack
Python, FastAPI, MySQL, Docker & Docker-Compose

## How to run

1. Run the MySQL DB with docker-compose (port 3307, because the user service DB is on 3306):
```
docker-compose up -d --build
```
The tables are created automatically from `resources/db-migrations/init.sql` (with 2 example questions).

2. Create venv and install requirements (Python 3.11):
```
python3 -m venv venv
source venv/bin/activate (mac / linux)  /  venv\Scripts\activate (windows)
pip install -r requirements.txt
```

3. Run the service (port 8081):
```
uvicorn main:app --port 8081 --reload
```

Swagger: http://localhost:8081/docs

Note - the user service should run on port 8000 (answering a question checks with the user service that the user exists and is registered).

## API

### Questions
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /question/ | Get all poll questions |
| GET | /question/{question_id} | Get question info |
| POST | /question/ | Create question |
| PUT | /question/{question_id} | Update question (not allowed if users already answered it) |
| DELETE | /question/{question_id} | Delete question + its answers |

### Answers
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /answer/ | Answer a question (registered users only, once per question) |
| PUT | /answer/{answer_id} | Update answer |
| DELETE | /answer/{answer_id} | Delete answer |
| DELETE | /answer/user/{user_id} | Delete all answers of a user (used by the user service) |

Answer body - `option_number` is 1-4:
```json
{
  "user_id": 1,
  "question_id": 1,
  "option_number": 2
}
```
Update answer body:
```json
{
  "option_number": 3
}
```

### Statistics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /statistics/question/{question_id}/options | How many users chose each option |
| GET | /statistics/question/{question_id}/answers_count | How many users answered the question |
| GET | /statistics/user/{user_id}/answers | The user answer to each question he answered |
| GET | /statistics/user/{user_id}/answers_count | How many questions the user answered |
| GET | /statistics/questions | All questions with options and how many users chose each option |

Postman collection is in the `postman` folder.

## Project structure
- controller - API endpoints
- service - business logic
- repository - DB queries
- model - entities (+ request / response models)
- api/internalApi - calls to the user service
- config - configuration

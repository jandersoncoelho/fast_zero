from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from src.schemas import (
    Message,
    UserPublicSchema,
    UserSchema,
    UserSchemaInDB,
    UsersListSchema,
)

app = FastAPI(
    title='Fast Zero',
    version='0.1.0',
    description='Projeto FastAPI para estudo',
)

database = []  # Simulando um banco de dados em memória


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá Mundo!'}


@app.get('/html', response_class=HTMLResponse)
def read_html():
    return """
        <html>
        <head>
            <title>Nosso olá mundo!</title>
        </head>
        <body>
            <h1> Olá Mundo </h1>
        </body>
        </html>"""


@app.post(
    '/users/', status_code=HTTPStatus.CREATED, response_model=UserPublicSchema
)
def create_user(user: UserSchema):
    user_with_id = UserSchemaInDB(id=len(database) + 1, **user.model_dump())

    database.append(user_with_id)

    return user_with_id


@app.get('/users/', status_code=HTTPStatus.OK, response_model=UsersListSchema)
def read_users():
    return {'users': database}

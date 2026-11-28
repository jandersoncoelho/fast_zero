from http import HTTPStatus

from fastapi import FastAPI

from src.schemas import Message

app = FastAPI(title='Fast Zero', version='0.1.0', description='Projeto FastAPI para estudo')


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'Olá Mundo!'}
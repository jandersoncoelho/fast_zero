from pydantic import BaseModel


class Message(BaseModel):
    message: str


class HTMLMessage(BaseModel):
    html: str

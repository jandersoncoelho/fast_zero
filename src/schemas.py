from pydantic import BaseModel, EmailStr


class Message(BaseModel):
    message: str


class HTMLMessage(BaseModel):
    html: str


class UserSchema(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserPublicSchema(BaseModel):
    id: int
    name: str
    email: EmailStr


class UserSchemaInDB(UserSchema):
    id: int


class UsersListSchema(BaseModel):
    users: list[UserPublicSchema]

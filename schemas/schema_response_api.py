from pydantic import BaseModel


class Item(BaseModel):
    input_text: str


class QueryResponse(BaseModel):
    reply: str

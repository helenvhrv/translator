from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware

from schemas.schema_response_api import Item, QueryResponse
from utils.model_loader import load_translation_model

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

tokenizer_ru_en, model_ru_en = load_translation_model("Helsinki-NLP/opus-mt-ru-en")
tokenizer_en_ru, model_en_ru = load_translation_model("Helsinki-NLP/opus-mt-en-ru")


def translate_user_query(text: str, tokenizer, model) -> str:
    inputs = tokenizer(text, return_tensors="pt")
    output = model.generate(**inputs, max_length=512)
    translated_text = tokenizer.batch_decode(output, skip_special_tokens=True)
    return translated_text[0]


@app.post("/translate_ru_en")
async def translate_ru_en(item: Item) -> QueryResponse:
    output = translate_user_query(item.input_text, tokenizer_ru_en, model_ru_en)

    return QueryResponse(reply=output)


@app.post("/translate_en-ru")
async def translate_en_ru(item: Item) -> QueryResponse:
    output = translate_user_query(item.input_text, tokenizer_en_ru, model_en_ru)

    return QueryResponse(reply=output)

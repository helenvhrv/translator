
from fastapi import FastAPI, HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

class Item(BaseModel):
    input_text: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

tokenizer_ru_en = AutoTokenizer.from_pretrained("Helsinki-NLP/opus-mt-ru-en")
model_ru_en = AutoModelForSeq2SeqLM.from_pretrained("Helsinki-NLP/opus-mt-ru-en")

tokenizer_en_ru = AutoTokenizer.from_pretrained("Helsinki-NLP/opus-mt-en-ru")
model_en_ru = AutoModelForSeq2SeqLM.from_pretrained("Helsinki-NLP/opus-mt-en-ru")

def translate_prompt(text, tokenizer, model):
        
    inputs = tokenizer(text, return_tensors="pt")
    output = model.generate(**inputs, max_length=512)
    translated_text = tokenizer.batch_decode(output, skip_special_tokens=True)
    return translated_text


@app.post("/translate_ru_en")
async def translate_ru_en(item: Item):
    
    output = translate_prompt(item.input_text, tokenizer_ru_en, model_ru_en)

    return JSONResponse(
        content=jsonable_encoder(
            {"input_text": item.input_text, "output_text": output}
        ),
        status_code=200
    )


@app.post("/translate_en-ru")
async def translate_en_ru(item: Item):
    
    output = translate_prompt(item.input_text, tokenizer_en_ru, model_en_ru)

    return JSONResponse(
        content=jsonable_encoder(
            {"input_text": item.input_text, "output_text": output}
        ),
        status_code=200
    )


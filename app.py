import os
from typing import Optional, List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()

app = FastAPI(title="Gemini Text Generation API", version="1.0.0")


def get_api_key() -> str:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="GEMINI_API_KEY is not set. Add it to the environment before starting the server.",
        )
    return api_key


class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=4000)
    temperature: Optional[float] = Field(0.7, ge=0.0, le=2.0)
    max_output_tokens: Optional[int] = Field(256, ge=1, le=2048)
    stop_sequences: Optional[List[str]] = Field(default=None)


class GenerateResponse(BaseModel):
    prompt: str
    text: str


class CompletionRequest(BaseModel):
    sentence: str = Field(..., min_length=1, max_length=500)
    temperature: Optional[float] = Field(0.2, ge=0.0, le=2.0)
    max_output_tokens: Optional[int] = Field(40, ge=1, le=256)


class CompletionResponse(BaseModel):
    sentence: str
    completion: str


@app.on_event("startup")
def configure_gemini() -> None:
    genai.configure(api_key=get_api_key())


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/generate", response_model=GenerateResponse)
def generate_text(payload: GenerateRequest) -> GenerateResponse:
    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash-lite")
        response = model.generate_content(
            payload.prompt,
            generation_config={
                "temperature": payload.temperature,
                "max_output_tokens": payload.max_output_tokens,
                "stop_sequences": payload.stop_sequences,
            },
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    text = getattr(response, "text", "")
    if not text:
        raise HTTPException(status_code=500, detail="No text returned by Gemini.")

    return GenerateResponse(prompt=payload.prompt, text=text)


@app.post("/complete", response_model=CompletionResponse)
def complete_sentence(payload: CompletionRequest) -> CompletionResponse:
    prompt = (
        "You are a sentence completion engine. "
        "Complete the sentence with ONE concrete continuation. "
        "Do not ask questions. Do not give options. "
        "Return only the completed sentence.\n"
        f'Sentence: "{payload.sentence}"'
    )
    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash-lite")
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": payload.temperature,
                "max_output_tokens": payload.max_output_tokens,
                "stop_sequences": ["\n", "?", ":"],
            },
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    text = getattr(response, "text", "")
    if not text:
        raise HTTPException(status_code=500, detail="No text returned by Gemini.")

    return CompletionResponse(sentence=payload.sentence, completion=text)

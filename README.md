# Gemini Text Generation API (FastAPI)

## Overview
This project exposes a simple text-generation API using Google Gemini (`gemini-1.5-flash`) and FastAPI. It accepts a prompt and returns generated text. The service is intentionally minimal and production-friendly, with explicit configuration through environment variables and basic health checks.

## Deliverables
- `app.py` - FastAPI application wired to Gemini.
- `requirements.txt` - Python dependencies.
- Detailed documentation (this file).
- Technical architecture diagram (Mermaid diagram below).

## Quick Start
1. Create and activate a virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Set the API key:
   - Windows PowerShell: `$env:GEMINI_API_KEY="your_api_key_here"`
   - macOS/Linux: `export GEMINI_API_KEY="your_api_key_here"`
4. Run the server:
   - `uvicorn app:app --reload`
5. Verify health:
   - `GET http://127.0.0.1:8000/health`

## API Documentation
FastAPI also provides interactive docs:
- Swagger UI: `/docs`
- ReDoc: `/redoc`

### Endpoint: Generate Text
`POST /generate`

**Request body**
```json
{
  "prompt": "Write a short paragraph about sustainable cities.",
  "temperature": 0.7,
  "max_output_tokens": 256
}
```

**Response**
```json
{
  "prompt": "Write a short paragraph about sustainable cities.",
  "text": "..."
}
```

**Field details**
- `prompt` (required): The input text for generation.
- `temperature` (optional): Creativity control (0.0–2.0). Higher = more creative.
- `max_output_tokens` (optional): Output length cap (1–2048).

## Configuration
The application reads the Gemini API key from:
- `GEMINI_API_KEY` (required)

If the key is missing, the app will return an HTTP 500 error during startup or on the first request.

## Error Handling
Common errors include:
- Missing `GEMINI_API_KEY` → `500` with a clear message.
- Gemini API errors → `500` with the provider error details.
- Empty responses → `500` with "No text returned by Gemini."

## Technical Architecture Diagram
```mermaid
flowchart LR
    U[Client / UI / cURL] -->|HTTP JSON| A[FastAPI app.py]
    A -->|SDK call| G[Gemini API]
    G -->|Generated text| A
    A -->|JSON response| U
```

## Project Structure
- `app.py` - Main FastAPI application.
- `requirements.txt` - Dependency pinning.
- `README.md` - Documentation and architecture diagram.
- `main.py` - Original sample file (not used by the server).

## Notes & Limitations
- The model name is fixed to `gemini-1.5-flash` for speed and cost efficiency.
- Input is limited to 4,000 characters to keep requests manageable.
- This is a baseline implementation; for production use, add authentication, request logging, and rate limiting.

## Inference Behavior: `/generate` vs `/complete`
`/generate` is general-purpose and may respond like a writing assistant (asking questions or offering options).  
`/complete` enforces sentence completion with strict prompting and stop sequences, producing a single concrete continuation.

Below are the captured requests and responses:

**POST /complete**
![POST /complete request](Screenshots/demo%20_post_complete_request.png)
![POST /complete response](Screenshots/demo_post_complete_response.png)

**POST /generate**
![POST /generate request](Screenshots/demo_generate_request.png)
![POST /generate response](Screenshots/demo_generate_response.png)

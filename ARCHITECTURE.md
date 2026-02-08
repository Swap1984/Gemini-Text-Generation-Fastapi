# Technical Architecture Diagram

```mermaid
flowchart LR
    U[Client / UI / cURL] -->|HTTP JSON| A[FastAPI app.py]
    A -->|SDK call| G[Gemini API]
    G -->|Generated text| A
    A -->|JSON response| U
```

from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

app = FastAPI()


@app.get("/healthCheck", name="healthCheck", response_class=PlainTextResponse)
def health_check() -> str:
    return "Api is working"

import sqlite3

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import PlainTextResponse

from card_catalog import CardSuggestion, find_card_prices, search_card_names

app = FastAPI()


@app.get("/healthCheck", name="healthCheck", response_class=PlainTextResponse)
def health_check() -> str:
    return "Api is working"


@app.get("/cardNames")
def card_names(q: str = Query(max_length=200)) -> list[CardSuggestion]:
    query = q.strip()
    if len(query) < 2:
        return []

    try:
        return search_card_names(query)
    except sqlite3.OperationalError as error:
        raise HTTPException(status_code=503, detail="Card catalog unavailable") from error


@app.get("/cardPrices")
def card_prices(
    cardmarketID: int = Query(gt=0, le=2**63 - 1),
) -> dict[str, float | None] | None:
    try:
        return find_card_prices(cardmarketID)
    except sqlite3.OperationalError as error:
        raise HTTPException(status_code=503, detail="Card prices unavailable") from error

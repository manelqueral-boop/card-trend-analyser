import sqlite3
from contextlib import closing
from pathlib import Path
from typing import TypedDict

DATABASE = Path(__file__).resolve().parents[3] / "data" / "cards.sqlite"


class CardSuggestion(TypedDict):
    cardmarketID: int
    label: str


def search_card_names(query: str) -> list[CardSuggestion]:
    prefix = query.replace("!", "!!").replace("%", "!%").replace("_", "!_") + "%"
    with closing(sqlite3.connect(f"{DATABASE.as_uri()}?mode=ro", uri=True)) as connection:
        rows = connection.execute(
            """
            SELECT cards.cardmarketID,
                (cards.name || ' - ' || COALESCE(expansions.name, 'Undefined expansion'))
                    COLLATE NOCASE AS suggestion
            FROM cards
            LEFT OUTER JOIN expansions ON cards.expansionID = expansions.cardmarketID
            WHERE cards.name LIKE ? ESCAPE '!'
            ORDER BY suggestion, cards.cardmarketID
            LIMIT 10
            """,
            (prefix,),
        )
        return [{"cardmarketID": card_id, "label": label} for card_id, label in rows]


def find_card_prices(cardmarket_id: int) -> dict[str, float | None] | None:
    with closing(sqlite3.connect(f"{DATABASE.as_uri()}?mode=ro", uri=True)) as connection:
        connection.row_factory = sqlite3.Row
        row = connection.execute(
            "SELECT * FROM prices WHERE cardmarketID = ?", (cardmarket_id,)
        ).fetchone()
        if row is None:
            return None
        return {field: row[field] for field in row.keys() if field != "cardmarketID"}

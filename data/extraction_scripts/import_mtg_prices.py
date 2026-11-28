import json
import sqlite3
from contextlib import closing
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1]
PRICE_FIELDS = (
    "avg", "low", "trend", "avg1", "avg7", "avg30",
    "avg-foil", "low-foil", "trend-foil", "avg1-foil", "avg7-foil", "avg30-foil",
)


def main() -> None:
    source = DATA_DIR / "mtg" / "mtg_prices.json"
    with source.open(encoding="utf-8") as file:
        price_guides = json.load(file)["priceGuides"]

    database = DATA_DIR / "cards.sqlite"
    price_columns = ", ".join(f'"{field}"' for field in PRICE_FIELDS)
    price_definitions = ", ".join(f'"{field}" REAL' for field in PRICE_FIELDS)
    placeholders = ", ".join("?" for _ in range(len(PRICE_FIELDS) + 1))

    with closing(sqlite3.connect(database)) as connection:
        with connection:
            connection.execute("BEGIN")
            connection.execute("DROP TABLE IF EXISTS prices")
            connection.execute(
                f"CREATE TABLE prices (cardmarketID INTEGER PRIMARY KEY, {price_definitions})"
            )
            connection.executemany(
                f"INSERT INTO prices (cardmarketID, {price_columns}) VALUES ({placeholders})",
                (
                    (guide["idProduct"], *(guide.get(field) for field in PRICE_FIELDS))
                    for guide in price_guides
                ),
            )

    print(f"Imported {len(price_guides)} prices into {database}.")


if __name__ == "__main__":
    main()

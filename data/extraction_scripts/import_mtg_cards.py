import json
import sqlite3
from contextlib import closing
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1]


def main() -> None:
    source = DATA_DIR / "mtg" / "mtg_cards.json"
    with source.open(encoding="utf-8") as file:
        products = json.load(file)["products"]

    database = DATA_DIR / "cards.sqlite"
    with closing(sqlite3.connect(database)) as connection:
        with connection:
            connection.execute("BEGIN")
            connection.execute("DROP TABLE IF EXISTS cards")
            connection.execute(
                """
                CREATE TABLE cards (
                    ID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    name TEXT NOT NULL,
                    expansionID INTEGER NOT NULL,
                    cardmarketID INTEGER NOT NULL
                )
                """
            )
            connection.executemany(
                "INSERT INTO cards (name, expansionID, cardmarketID) VALUES (?, ?, ?)",
                (
                    (product["name"], product["idExpansion"], product["idProduct"])
                    for product in products
                ),
            )

    print(f"Imported {len(products)} cards into {database}.")


if __name__ == "__main__":
    main()

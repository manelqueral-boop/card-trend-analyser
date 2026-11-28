import json
import sqlite3
from contextlib import closing
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1]


def main() -> None:
    source = DATA_DIR / "mtg" / "mtg_expansions.json"
    database = DATA_DIR / "cards.sqlite"
    with source.open(encoding="utf-8") as file:
        expansions = json.load(file)["data"]

    rows = [
        (expansion["mcmId"], expansion["mcmName"])
        for expansion in expansions
        if expansion.get("mcmId") is not None and expansion.get("mcmName")
    ]

    with closing(sqlite3.connect(database)) as connection:
        with connection:
            connection.execute("BEGIN")
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS expansions (
                    ID INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
                    cardmarketID INTEGER NOT NULL UNIQUE,
                    name TEXT NOT NULL
                )
                """
            )
            connection.executemany(
                """
                INSERT INTO expansions (cardmarketID, name)
                VALUES (?, ?)
                ON CONFLICT(cardmarketID) DO UPDATE SET name = excluded.name
                WHERE expansions.name IS NOT excluded.name
                """,
                rows,
            )

    print(f"Imported {len(rows)} expansions into {database}.")
    print(f"Skipped {len(expansions) - len(rows)} entries missing Cardmarket fields.")


if __name__ == "__main__":
    main()

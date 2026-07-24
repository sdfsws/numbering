#!/usr/bin/env python3
"""Initialize the SQLite database used by the PAD voucher archiver."""

from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", default="data/vouchers.sqlite3")
    parser.add_argument("--schema", default="database/schema.sql")
    args = parser.parse_args()

    db_path = Path(args.db)
    schema_path = Path(args.schema)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as connection:
        connection.executescript(schema_path.read_text(encoding="utf-8"))

    print(f"Initialized database: {db_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

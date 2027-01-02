# ruff: noqa: F401  (стартова версія: ці імпорти вам знадобляться)
"""Fetch official UAH exchange rates from the National Bank of Ukraine (NBU) into pandas.

Step 2·0 practice: we are an HTTP *client* here. Run:

    uv run python -m scripts.nbu_rates --valcode USD --start 2026-11-24 --end 2026-11-28
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

import httpx
import pandas as pd

NBU_BASE_URL = "https://bank.gov.ua"
RANGE_PATH = "/NBU_Exchange/exchange_site"
TIMEOUT = httpx.Timeout(10.0)


def build_client(transport: httpx.BaseTransport | None = None) -> httpx.Client:
    """Create an HTTP client. Tests pass a mock transport instead of the real network."""
    return httpx.Client(base_url=NBU_BASE_URL, timeout=TIMEOUT, transport=transport)


def fetch_rates(client: httpx.Client, valcode: str, start: date, end: date) -> list[dict]:
    """TODO. Перевірте, що start не пізніше за end (інакше ValueError). Надішліть GET на
    RANGE_PATH з параметрами start, end, valcode, sort, order, json. Перевірте статус і
    те, що відповідь є списком.
    """
    if start > end:
        raise ValueError(f"Start date {start} is later than end date {end}")
    params = {
        "start": start.strftime("%Y%m%d"),
        "end": end.strftime("%Y%m%d"),
        "valcode": valcode.lower(),
        "sort": "exchangedate",
        "order": "desc",
        "json": "",
    }
    response = client.get(RANGE_PATH, params=params)
    response.raise_for_status()
    data = response.json()
    if not isinstance(data, list):
        raise TypeError(f"Expected a list, got {type(data)}")
    return data


def to_dataframe(records: list[dict]) -> pd.DataFrame:
    """TODO. Залиште колонки exchangedate, cc, rate, calcdate. Дати розберіть за форматом
    НБУ, курс зробіть числом за одну одиницю валюти, відсортуйте за датою. Для
    порожнього списку поверніть порожню таблицю з тими самими колонками.
    """
    raise NotImplementedError("TODO: напишіть цю функцію")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="NBU exchange rates to CSV")
    parser.add_argument("--valcode", default="USD", help="currency code, e.g. USD, EUR, PLN")
    parser.add_argument("--start", type=date.fromisoformat, required=True, help="YYYY-MM-DD")
    parser.add_argument("--end", type=date.fromisoformat, required=True, help="YYYY-MM-DD")
    parser.add_argument("--out", type=Path, default=Path("data/local/nbu_rates.csv"))
    args = parser.parse_args(argv)

    with build_client() as client:
        df = to_dataframe(fetch_rates(client, args.valcode, args.start, args.end))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.out, index=False)
    print(df.to_string(index=False))
    print(f"\nSaved {len(df)} rows to {args.out}")


if __name__ == "__main__":
    main()

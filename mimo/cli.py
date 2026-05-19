from __future__ import annotations

import json as _json
from typing import Optional

import typer
from rich import print

from .client import ApiClient

app = typer.Typer(add_completion=False, help="Mimo API template CLI")


@app.command()
def ping() -> None:
    """Health check the configured API."""
    with ApiClient() as c:
        try:
            data = c.ping()
            print({"ok": True, "data": data})
        except Exception as exc:
            print({"ok": False, "error": str(exc)})
            raise typer.Exit(code=1)


@app.command()
def submit(
    data: str = typer.Option(..., "--data", "-d", help="JSON payload to submit"),
) -> None:
    """Submit a JSON payload to the API."""
    try:
        payload = _json.loads(data)
    except _json.JSONDecodeError as exc:
        print({"ok": False, "error": f"invalid JSON: {exc}"})
        raise typer.Exit(code=2)

    with ApiClient() as c:
        try:
            data_out = c.submit(payload)
            print({"ok": True, "data": data_out})
        except Exception as exc:
            print({"ok": False, "error": str(exc)})
            raise typer.Exit(code=1)


def main() -> None:
    app()


if __name__ == "__main__":
    main()

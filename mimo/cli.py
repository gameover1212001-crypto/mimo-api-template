"""Command-line interface for the Mimo Agent Stack."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .client import MimoClient, MimoError


def _cmd_ask(args: argparse.Namespace) -> int:
    client = MimoClient.from_env()
    answer = client.ask(
        args.prompt,
        system=args.system,
        image_path=args.image,
        temperature=args.temperature,
        max_tokens=args.max_tokens,
    )
    print(answer)
    return 0


def _cmd_tts(args: argparse.Namespace) -> int:
    client = MimoClient.from_env()
    out = Path(args.out)
    client.tts(args.text, voice=args.voice, out_path=out)
    print(f"Audio saved to: {out}")
    return 0


def _cmd_ingest(args: argparse.Namespace) -> int:
    client = MimoClient.from_env()
    src = Path(args.path)
    if not src.exists():
        raise MimoError(f"Path not found: {src}")
    text = src.read_text(encoding="utf-8", errors="ignore")
    answer = client.ask(
        f"Summarize this file. Highlight risks and TODOs.\n\n---\n{text[:8000]}",
        max_tokens=512,
    )
    print(answer)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mimo",
        description="Mimo Agent Stack CLI — talk to Xiaomi MiMo V2.5 from your terminal.",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    ask = sub.add_parser("ask", help="Run a single prompt")
    ask.add_argument("prompt")
    ask.add_argument("--system", default=None)
    ask.add_argument("--image", default=None, help="Path to image for multimodal input")
    ask.add_argument("--temperature", type=float, default=0.4)
    ask.add_argument("--max-tokens", type=int, default=1024)
    ask.set_defaults(func=_cmd_ask)

    tts = sub.add_parser("tts", help="Generate speech audio from text")
    tts.add_argument("text")
    tts.add_argument("--voice", default="default")
    tts.add_argument("--out", default="brief.mp3")
    tts.set_defaults(func=_cmd_tts)

    ingest = sub.add_parser("ingest", help="Summarize a local file")
    ingest.add_argument("path")
    ingest.set_defaults(func=_cmd_ingest)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except MimoError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

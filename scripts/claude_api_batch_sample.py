"""
Claude API batch generation sample for BSW TERASOLUNA.NET Replacement Demo V02.
This script is intentionally a sample. Do not commit API keys.
Set ANTHROPIC_API_KEY and CLAUDE_BATCH_MODEL in local environment or .env.
"""

import argparse
import os
from pathlib import Path

import anthropic
from dotenv import load_dotenv

load_dotenv()
MODEL = os.getenv("CLAUDE_BATCH_MODEL", "REPLACE_WITH_APPROVED_CLAUDE_BATCH_MODEL")


def read(path: str) -> str:
    p = Path(path)
    return p.read_text(encoding="utf-8") if p.exists() else ""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="legacy-net-demo/sql/queries.sql")
    parser.add_argument("--output", default="migration-and-comparison/sql-inventory/sql_inventory_draft.md")
    args = parser.parse_args()

    if MODEL == "REPLACE_WITH_APPROVED_CLAUDE_BATCH_MODEL":
        raise RuntimeError("Set CLAUDE_BATCH_MODEL to an approved model for your environment.")

    client = anthropic.Anthropic()
    system = read("prompts/04_CLAUDE_API_BATCH_PROMPTS.md")
    source = read(args.source)

    user = f"""
以下の疑似Legacy .NET SQL一覧から、SQL資産整理表をMarkdownで作成してください。
本番データや秘密情報は含めない前提です。

<input>
{source}
</input>
"""

    message = client.messages.create(
        model=MODEL,
        max_tokens=8000,
        system=system,
        messages=[{"role": "user", "content": user}],
    )

    text = "".join(block.text for block in message.content if hasattr(block, "text"))
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

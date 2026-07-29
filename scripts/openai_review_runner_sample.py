"""
Script mẫu gọi OpenAI API để review độc lập cho Demo Thay thế TERASOLUNA.NET của BSW V02.
Script này chỉ mang tính chất mẫu (sample). Không commit API key.
Thiết lập OPENAI_API_KEY và OPENAI_REVIEW_MODEL trong biến môi trường cục bộ hoặc file .env.
"""

import argparse
import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = os.getenv("OPENAI_REVIEW_MODEL", "REPLACE_WITH_APPROVED_OPENAI_REVIEW_MODEL")

# Chỉ khớp khi từ khóa credential đi kèm giá trị thật (key=value / key: value),
# không khớp khi từ khóa chỉ được nhắc tới trong văn bản chính sách/tài liệu.
# Giá trị bắt buộc bắt đầu bằng ký tự chữ/số (secret thật luôn như vậy) và không
# chứa "|"/"\" — nhờ đó không tự khớp vào mã nguồn regex hay các ví dụ minh họa
# kiểu "Password=|User ID=..." (dấu ba chấm không phải chữ/số nên không còn khớp).
# Khoảng trắng quanh dấu "="/":" chỉ cho phép space/tab (không cho phép xuống dòng)
# để không nhầm giá trị rỗng của 1 dòng với tên biến ở dòng kế tiếp (ví dụ
# "OPENAI_API_KEY=\nOPENAI_REVIEW_MODEL=..." trong env.local.template).
VALUE_LEAK_PATTERN = re.compile(
    r"(Password=[A-Za-z0-9][^\s|\\]{2,}|User ID=[A-Za-z0-9][^\s|\\]{2,}"
    r"|api[_-]?key[ \t]*[:=][ \t]*['\"]?[A-Za-z0-9_\-]{8,}"
    r"|SECRET[ \t]*[:=][ \t]*['\"]?[A-Za-z0-9][^\s|\\]{7,}"
    r"|HULFT_PASSWORD[ \t]*[:=][ \t]*[A-Za-z0-9][^\s|\\]{2,}"
    r"|-----BEGIN[ A-Z]*PRIVATE KEY-----)",
    re.IGNORECASE,
)

# Chỉ có ý nghĩa với input git_diff: báo động khi có file nguy hiểm thực sự được
# thêm/sửa trong Git, không phải khi tên file đó chỉ được nhắc tới trong văn bản
# (ví dụ trong .gitignore/tài liệu bảo mật).
DIFF_HEADER_PATTERN = re.compile(r"^diff --git a/(\S+) b/(\S+)")
DANGEROUS_PATH_PATTERN = re.compile(
    r"(\.env(\.|$)|\.pfx$|\.pem$|\.p12$|\.lic$|(^|/)secrets/)", re.IGNORECASE
)


def read(path: str) -> str:
    p = Path(path)
    return p.read_text(encoding="utf-8") if p.exists() else ""


def check_dangerous_paths(git_diff_text: str) -> list:
    hits = []
    for line in git_diff_text.splitlines():
        m = DIFF_HEADER_PATTERN.match(line)
        if m and (DANGEROUS_PATH_PATTERN.search(m.group(1)) or DANGEROUS_PATH_PATTERN.search(m.group(2))):
            hits.append(line)
    return hits


def ensure_safe(label: str, text: str) -> None:
    if VALUE_LEAK_PATTERN.search(text):
        raise RuntimeError(f"Potential real secret value detected in {label}. Stop before external API review.")
    if label == "git_diff":
        hits = check_dangerous_paths(text)
        if hits:
            raise RuntimeError(
                f"Dangerous file path added/changed in git diff: {hits}. Stop before external API review."
            )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticket-id", default=os.getenv("TICKET_ID", "DEMO-XXX"))
    parser.add_argument("--ticket-title", default=os.getenv("TICKET_TITLE", "Unknown"))
    args = parser.parse_args()

    if MODEL == "REPLACE_WITH_APPROVED_OPENAI_REVIEW_MODEL":
        raise RuntimeError("Set OPENAI_REVIEW_MODEL to an approved model for your environment.")

    ticket_id = args.ticket_id
    ticket_title = args.ticket_title

    inputs = {
        "spec_pack": read(f"docs/changes/{ticket_id}/spec-pack.md"),
        "review_checklist": read("checklists/HUMAN_REVIEW_CHECKLIST.md"),
        "asset_mapping": read("migration-and-comparison/asset-mapping/asset_mapping.md"),
        "sql_inventory": read("migration-and-comparison/sql-inventory/sql_inventory.md"),
        "git_diff": read("tmp/git_diff.txt"),
        "test_results": read("tmp/test_results.txt"),
    }

    for label, text in inputs.items():
        ensure_safe(label, text)

    schema = json.loads(read("templates/openai_review_schema.json"))

    user_prompt = f"""
以下の変更をレビューしてください。

<project>BSW TERASOLUNA.NET Replacement Demo V02</project>
<context>
このデモは、F-GDC実仕様の完全再現ではなく、TERASOLUNA.NET + .NET Framework + VB.NETで発生しがちな構造・課題・移行論点を小さく再現し、.NET 10 LTS + ASP.NET Core + C# + SQL Serverへ移行する流れを説明するためのものです。
業務テーマは商品中計ミニ業務です。
Legacy .NET Demoは原則としてコンパイル必須ではない疑似資産です。
</context>
<ticket>
TICKET_ID: {ticket_id}
TICKET_TITLE: {ticket_title}
</ticket>
<spec_pack>{inputs['spec_pack']}</spec_pack>
<review_checklist>{inputs['review_checklist']}</review_checklist>
<asset_mapping>{inputs['asset_mapping']}</asset_mapping>
<sql_inventory>{inputs['sql_inventory']}</sql_inventory>
<git_diff>{inputs['git_diff']}</git_diff>
<test_results>{inputs['test_results']}</test_results>
出力はJSONのみ。
Chỉ xuất JSON theo đúng schema. Toàn bộ nội dung text (summary, description, recommendation, questions...) phải viết bằng tiếng Việt.
"""

    system_prompt = read("prompts/03_OPENAI_API_REVIEW_PROMPTS_vi.md")
    client = OpenAI()
    response = client.responses.create(
        model=MODEL,
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": "openai_review_result",
                "schema": schema,
                "strict": True,
            }
        },
    )

    out = response.output_text
    out_path = Path(f"docs/changes/{ticket_id}/openai-review.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()

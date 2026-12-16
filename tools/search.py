"""Search the public JURIS-VET DZ catalogue with Python 3."""
import argparse
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def normalize(value):
    value = unicodedata.normalize("NFKD", str(value or "")).casefold()
    return "".join(
        str(unicodedata.decimal(c)) if c.isdecimal() else c
        for c in value
        if not unicodedata.combining(c) and c != "ـ"
    ).replace("ى", "ي")


def search(records, query):
    tokens = normalize(query).split()
    for record in records:
        hay = normalize(" ".join(str(record.get(k) or "") for k in (
            "id", "number", "title_ar", "title_fr", "signature_date",
            "publication_date", "journal_number")))
        if all(token in hay for token in tokens):
            yield record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Number, title, or words in Arabic or French")
    parser.add_argument("--json", action="store_true", help="Return matching records as JSON")
    args = parser.parse_args()
    records = json.loads((ROOT / "data" / "index.json").read_text(encoding="utf-8"))
    results = list(search(records, args.query))
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print(f"{len(results)} نتيجة")
        for r in results:
            print(f"{r['id']} | {r['title_ar'] or r['title_fr'] or ''}")
            print(f"  {r['title_fr'] or ''}")
            print(f"  السريان المسجل: {r['legal_status']} ({r['status_as_of'] or 'غير مؤرخ'})")
            for lang in ("ar", "fr"):
                if r[f"joradp_{lang}"]:
                    print(f"  {lang.upper()} {r[f'joradp_{lang}']}")

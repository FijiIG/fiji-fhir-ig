#!/usr/bin/env python3
"""
csv_to_fsh.py - Convert a CSV of codes/descriptions into FSH CodeSystem concept lines.

Usage:
    python csv_to_fsh.py path/to/codes.csv

Input:
    - Column 1 = code (id), column 2 = description.
    - The first row is treated as headings and ignored.
    - Any additional columns are ignored.

Output (written alongside the input CSV):
    - <basename>.fsh : one line per valid concept, e.g.  * #ABC "Some description"
    - <basename>.txt : errors and warnings report

Checks:
    a. Missing code or description
    b. Code or description containing no alphanumeric characters (e.g. "????", ".....")
    c. Duplicate codes (first occurrence is kept; later occurrences are reported and skipped)
    Warnings (rows are still written to the .fsh file):
      - Codes containing spaces; these are written as quoted codes, e.g.  * #"AB 12" "Desc"
      - Multiple codes sharing the same description (compared case-insensitively,
        ignoring extra whitespace).
"""

import argparse
import csv
import io
import os
import sys
from collections import defaultdict


def has_alnum(text: str) -> bool:
    """True if the string contains at least one alphanumeric character."""
    return any(ch.isalnum() for ch in text)


def fsh_escape(text: str) -> str:
    """Escape backslashes and double quotes for use inside an FSH string literal."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def normalise_description(text: str) -> str:
    """Normalise a description for duplicate-description comparison."""
    return " ".join(text.split()).casefold()


def read_text(csv_path: str, encoding: str | None):
    """
    Read the CSV file as text.
    If an encoding is given, use it. Otherwise try UTF-8 (with or without a BOM),
    then fall back to Windows-1252 (Excel's usual "CSV" save format on Windows).
    Returns (text, encoding_used), or (None, None) if the file can't be decoded.
    """
    with open(csv_path, "rb") as f:
        data = f.read()

    candidates = [encoding] if encoding else ["utf-8-sig", "cp1252"]
    for enc in candidates:
        try:
            return data.decode(enc), enc
        except UnicodeDecodeError as e:
            last_error = e
        except LookupError:
            print(f"Error: unknown encoding '{enc}'", file=sys.stderr)
            return None, None

    print(
        f"Error: could not decode {csv_path} using {', '.join(candidates)} ({last_error}).\n"
        "Try specifying the encoding, e.g.  --encoding latin-1",
        file=sys.stderr,
    )
    return None, None


def convert(csv_path: str, encoding: str | None = None) -> int:
    if not os.path.isfile(csv_path):
        print(f"Error: input file not found: {csv_path}", file=sys.stderr)
        return 1

    directory = os.path.dirname(os.path.abspath(csv_path))
    base = os.path.splitext(os.path.basename(csv_path))[0]
    fsh_path = os.path.join(directory, base + ".fsh")
    err_path = os.path.join(directory, base + ".txt")

    errors = []                     # list of strings
    fsh_lines = []                  # list of strings
    first_seen_code = {}            # code -> row number of first occurrence
    desc_to_codes = defaultdict(list)  # normalised description -> [(code, row, original desc)]
    space_warnings = []             # codes containing whitespace (quoted in output)
    blank_rows = 0
    data_rows = 0

    text, encoding_used = read_text(csv_path, encoding)
    if text is None:
        return 1

    with io.StringIO(text, newline="") as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header row

        # Row numbers match the CSV file: header is row 1, first data row is row 2.
        for row_num, row in enumerate(reader, start=2):
            # Skip completely empty rows (all cells blank)
            if not row or all(not cell.strip() for cell in row):
                blank_rows += 1
                continue

            data_rows += 1
            # Non-breaking spaces (common in Excel exports) become normal spaces
            code = row[0].replace("\xa0", " ").strip() if len(row) > 0 else ""
            desc = row[1].replace("\xa0", " ").strip() if len(row) > 1 else ""

            row_problems = []

            # (a) missing values
            if not code:
                row_problems.append("missing code")
            if not desc:
                row_problems.append("missing description")

            # (b) no alphanumeric characters
            if code and not has_alnum(code):
                row_problems.append(f"code has no alphanumeric characters: '{code}'")
            if desc and not has_alnum(desc):
                row_problems.append(f"description has no alphanumeric characters: '{desc}'")

            # (c) duplicate codes (only meaningful if the code itself is usable)
            if code and has_alnum(code):
                if code in first_seen_code:
                    row_problems.append(
                        f"duplicate code '{code}' (first seen at row {first_seen_code[code]})"
                    )
                else:
                    first_seen_code[code] = row_num

            if row_problems:
                shown = f"code='{code}', description='{desc}'"
                errors.append(f"Row {row_num}: {'; '.join(row_problems)}  [{shown}]")
                continue

            # Codes containing whitespace must be quoted in FSH: #"{code}"
            if any(ch.isspace() for ch in code):
                fsh_code = f'#"{fsh_escape(code)}"'
                space_warnings.append(
                    f"Row {row_num}: code '{code}' contains spaces - written as quoted code {fsh_code}"
                )
            else:
                fsh_code = f"#{code}"

            fsh_lines.append(f'* {fsh_code} "{fsh_escape(desc)}"')
            desc_to_codes[normalise_description(desc)].append((code, row_num, desc))

    # Warnings: multiple codes sharing the same description
    warnings = list(space_warnings)
    for entries in desc_to_codes.values():
        if len(entries) > 1:
            codes = ", ".join(f"'{c}' (row {r})" for c, r, _ in entries)
            warnings.append(
                f"Description '{entries[0][2]}' is used by multiple codes: {codes}"
            )

    with open(fsh_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(fsh_lines))
        if fsh_lines:
            f.write("\n")

    with open(err_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"Source file: {os.path.basename(csv_path)}  (read as {encoding_used})\n")
        f.write(f"Data rows read: {data_rows}  (blank rows skipped: {blank_rows})\n")
        f.write(f"Concepts written to {os.path.basename(fsh_path)}: {len(fsh_lines)}\n")
        f.write(f"Rows rejected: {len(errors)}\n")
        f.write(f"Warnings: {len(warnings)}\n\n")

        f.write("ERRORS (rows not written to the .fsh file)\n")
        f.write("=" * 42 + "\n")
        f.write("\n".join(errors) + "\n" if errors else "None\n")

        f.write("\nWARNINGS (rows were written to the .fsh file)\n")
        f.write("=" * 46 + "\n")
        f.write("\n".join(warnings) + "\n" if warnings else "None\n")

    print(f"Wrote {len(fsh_lines)} concept(s) to {fsh_path}")
    print(f"Wrote {len(errors)} error(s) and {len(warnings)} warning(s) to {err_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert a CSV (code, description) into FSH CodeSystem concept lines."
    )
    parser.add_argument("csv_file", help="Path to the input CSV file")
    parser.add_argument(
        "--encoding",
        help="Encoding of the CSV file (default: try UTF-8, then Windows-1252)",
    )
    args = parser.parse_args()
    return convert(args.csv_file, args.encoding)


if __name__ == "__main__":
    sys.exit(main())

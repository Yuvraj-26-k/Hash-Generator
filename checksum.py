"""Compute or verify the SHA-256 checksum of a local file."""
import argparse
import hashlib
import hmac
from pathlib import Path
import re
import sys


def checksum(filename, expected):
    if expected is not None and not re.fullmatch(r"[0-9A-Fa-f]{64}", expected):
        raise ValueError("expected checksum must contain exactly 64 hexadecimal digits")
    with filename.open("rb") as source:
        digest = hashlib.file_digest(source, "sha256").hexdigest()
    print(digest)
    if expected is not None and not hmac.compare_digest(digest, expected.lower()):
        print("Checksum mismatch.", file=sys.stderr)
        return 1
    return 0


def interactive_menu():
    print("+----------------------------+")
    print("|     SHA-256 CHECKSUMS      |")
    print("+----------------------------+")
    try:
        while True:
            choice = input("\n[1] Calculate  [2] Verify  [0] Exit\n> ").strip()
            if choice in {"", "0"}:
                return 0
            if choice not in {"1", "2"}:
                print("Choose 1, 2, or 0.")
                continue
            filename = input("File path (blank to go back): ").strip()
            if not filename:
                continue
            expected = input("Expected SHA-256: ").strip() if choice == "2" else None
            try:
                status = checksum(Path(filename), expected)
                if choice == "2" and status == 0:
                    print("Checksum verified.")
            except (OSError, ValueError) as error:
                print(f"checksum: {error}", file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--check", metavar="SHA256", help="Expected 64-digit hex checksum")
    args = parser.parse_args()
    if args.file is None:
        if args.check is None and sys.stdin.isatty():
            return interactive_menu()
        parser.error("provide a file path")
    try:
        return checksum(args.file, args.check)
    except ValueError as error:
        parser.error(str(error))
    except OSError as error:
        parser.exit(1, f"checksum: {error}\n")


if __name__ == "__main__":
    sys.exit(main())

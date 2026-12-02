"""Compute or verify the SHA-256 checksum of a local file."""
import argparse
import hashlib
import hmac
from pathlib import Path
import re
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--check", metavar="SHA256", help="Expected 64-digit hex checksum")
    args = parser.parse_args()
    if args.check is not None and not re.fullmatch(r"[0-9A-Fa-f]{64}", args.check):
        parser.error("expected checksum must contain exactly 64 hexadecimal digits")
    try:
        with args.file.open("rb") as source:
            checksum = hashlib.file_digest(source, "sha256").hexdigest()
    except OSError as error:
        parser.exit(1, f"checksum: {error}\n")
    print(checksum)
    if args.check is not None and not hmac.compare_digest(checksum, args.check.lower()):
        print("Checksum mismatch.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

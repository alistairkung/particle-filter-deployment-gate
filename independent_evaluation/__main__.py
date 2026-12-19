"""Run the development benchmark or resume the explicitly released inventory."""

import argparse
from pathlib import Path

from .models import RESULTS
from .run import execute


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    commands.add_parser("development").add_argument("directory", type=Path)
    commands.add_parser("independent").add_argument(
        "--owner-authorised-freeze", required=True
    )
    args = parser.parse_args()
    if args.mode == "development":
        execute(args.mode, args.directory, None)
    else:
        execute(args.mode, RESULTS / "evaluation", args.owner_authorised_freeze)


if __name__ == "__main__":
    main()

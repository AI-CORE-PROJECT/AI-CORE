"""Export the AI-CORE activation setting without publishing local config."""

import argparse
from pathlib import Path
import sys
import tomllib


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_settings = Path(__file__).resolve().parents[2] / "settings.toml"
    parser.add_argument("--settings", type=Path, default=default_settings)
    args = parser.parse_args()

    try:
        with args.settings.open("rb") as source:
            enabled = tomllib.load(source).get("ai_core_enabled", False)
    except (OSError, UnicodeError, tomllib.TOMLDecodeError):
        sys.exit("Unable to read valid TOML from the AI-CORE settings file.")
    if not isinstance(enabled, bool):
        sys.exit("The top-level ai_core_enabled setting must be a boolean.")

    print("ai_core_enabled = true" if enabled else "ai_core_enabled = false")


if __name__ == "__main__":
    main()

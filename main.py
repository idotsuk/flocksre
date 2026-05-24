import json
import sys

from dotenv import load_dotenv

from triage import triage


def main() -> None:
    load_dotenv()
    payload = json.load(sys.stdin)
    result = triage(payload)
    sys.stdout.write(result.model_dump_json(indent=2) + "\n")


if __name__ == "__main__":
    main()

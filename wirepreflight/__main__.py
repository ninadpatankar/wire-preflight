import argparse
import json
import sys
from .core import InputError, evaluate, load_input

def main(argv=None):
    p = argparse.ArgumentParser(description="Offline USD-INR transfer preflight; never executes a transfer.")
    p.add_argument("input", help="JSON input file, or - for stdin")
    args = p.parse_args(argv)
    try:
        if args.input == "-":
            data = sys.stdin.buffer.read(65537)
        else:
            with open(args.input, "rb") as f:
                data = f.read(65537)
        result = evaluate(load_input(data))
    except (InputError, OSError) as exc:
        print(f"Invalid input: {exc if isinstance(exc, InputError) else 'unable to read input'}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return 1 if result["status"] == "HOLD" else 0

if __name__ == "__main__":
    raise SystemExit(main())

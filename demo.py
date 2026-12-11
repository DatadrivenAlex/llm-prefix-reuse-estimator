'Estimate token-prefix reuse with exact prefixes, a bounded cache and model-specific namespaces.'

from collections import OrderedDict
from hashlib import sha256
import json


def analyze(data):
    size, cap = data["block_size"], data["capacity"]
    if type(size) is not int or type(cap) is not int or size < 1 or cap < 0:
        raise ValueError("invalid block size or capacity")
    cache = OrderedDict()
    result = []
    for request in data["requests"]:
        model, tokens = request["model"], request["tokens"]
        if any(type(token) is not int or token < 0 for token in tokens):
            raise ValueError("tokens must be nonnegative integers")
        digest = sha256()
        boundaries = []
        for start in range(0, len(tokens) - size + 1, size):
            digest.update(json.dumps(tokens[start:start+size], separators=(",", ":")).encode())
            boundaries.append((model, digest.digest()))
        hits = 0
        for key in boundaries:
            if key not in cache:
                break
            hits += size
        for key in boundaries:
            cache[key] = None
            cache.move_to_end(key)
            if len(cache) > cap:
                cache.popitem(last=False)
        result.append({"model": model, "input_tokens": len(tokens), "reused_tokens": hits})
    return result


import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input file")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(analyze(payload), indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()

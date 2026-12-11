# LLM Prefix Reuse Estimator

Estimate token-prefix reuse with exact prefixes, a bounded cache and model-specific namespaces.

Input: `requests` with `model` and `tokens` (pretokenized integer IDs), `block_size`, and cache `capacity` in prefix boundaries. Hits are counted only along consecutive complete blocks. Boundaries are stored in an LRU keyed by model and SHA-256 of the prefix; partial blocks are never credited. This is a deterministic accounting simulator, not a provider cache, pricing quote, tokenizer, or latency benchmark.

## Run locally

Python 3.11+; no third-party dependencies.

```sh
python demo.py example.json
python -m unittest discover -v
```

`example.json` contains synthetic input for the demo.

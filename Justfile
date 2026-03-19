help:
    just --list

generate-neg-fingerprint:
    python utils/pkix-neg-fingerprints.py --output out/neg-fingerprint.json

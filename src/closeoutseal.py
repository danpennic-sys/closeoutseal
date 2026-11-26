#!/usr/bin/env python3
"""CloseoutSeal — local-first construction closeout evidence sealer."""

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives import serialization

def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()

def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def load_or_generate_key(key_path="closeoutseal-private.pem"):
    if os.path.exists(key_path):
        with open(key_path, "rb") as f:
            return serialization.load_pem_private_key(f.read(), password=None)
    private_key = ed25519.Ed25519PrivateKey.generate()
    pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )
    with open(key_path, "wb") as f:
        f.write(pem)
    print(f"Generated new private key: {key_path}")
    return private_key

def seal_package(payload: dict, private_key) -> dict:
    payload_bytes = canonical_json(payload)
    payload_hash = hashlib.sha256(payload_bytes).digest()
    signature = private_key.sign(payload_hash)
    public_key = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw
    )
    return {
        "version": "1",
        "payload": payload_bytes.decode('utf-8') if False else base64.b64encode(payload_bytes).decode(),  # placeholder; real uses raw
        "payload_hash": payload_hash.hex(),
        "signature": signature.hex(),
        "public_key": public_key.hex(),
        "alg": "ed25519"
    }

import base64

def main():
    parser = argparse.ArgumentParser(description="CloseoutSeal — seal closeout evidence packs")
    parser.add_argument("--json", help="Input JSON file with closeout records")
    parser.add_argument("--out", default="sealed-closeout.json", help="Output sealed pack")
    parser.add_argument("--demo", action="store_true", help="Run demo with sample data")
    args = parser.parse_args()

    private_key = load_or_generate_key()

    if args.demo or not args.json:
        payload = {
            "type": "closeout_package",
            "project": "Demo Project - Main Street Renovation",
            "as_builts": [{"sheet": "A-101", "hash": "sha256:demo..."}],
            "warranties": [{"item": "HVAC units", "duration": "5 years", "hash": "sha256:demo..."}],
            "om_manuals": [{"system": "Electrical", "hash": "sha256:demo..."}],
            "status": "ready_for_turnover",
            "sealed_at": datetime.now(timezone.utc).isoformat()
        }
        print("Running demo...")
    else:
        with open(args.json) as f:
            payload = json.load(f)

    sealed = seal_package(payload, private_key)
    with open(args.out, "w") as f:
        json.dump(sealed, f, indent=2)
    print(f"Sealed pack written to {args.out}")
    print("Verify with: qg verify", args.out)

if __name__ == "__main__":
    main()

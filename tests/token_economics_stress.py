#!/usr/bin/env python3
"""
tests/token_economics_stress.py — Antigravity Engineering Context Caching & Economics Benchmark
Architecture: @andrej (ai-systems-engineer) | Quality Gate: @carmack (qa-engineer)
Zero external dependencies (Python 3.10+ standard library).
"""
import json
import os
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import cache_manager  # noqa: E402

BUNDLE_PATH = REPO_ROOT / "portable" / "system_context_v5.json"
CACHE_THRESHOLD = 32768


def run_benchmark() -> int:
    assert BUNDLE_PATH.is_file(), f"Bundle non trovato: {BUNDLE_PATH}"
    raw_content = BUNDLE_PATH.read_text(encoding="utf-8")

    # 1. Benchmark 100 iterazioni deserializzazione
    t0 = time.perf_counter()
    for _ in range(100):
        obj = json.loads(raw_content)
    load_time = (time.perf_counter() - t0) / 100 * 1000  # ms

    # 2. Benchmark 100 iterazioni serializzazione
    t1 = time.perf_counter()
    for _ in range(100):
        _ = json.dumps(obj)
    dump_time = (time.perf_counter() - t1) / 100 * 1000  # ms

    # 3. Verifiche di integrità e freschezza dinamica (Zero Drift)
    expected_fp = cache_manager.calculate_bundle_fingerprint(cache_manager.load_raw_sources())
    stats = obj.get("stats", {})
    tokens = stats.get("estimated_tokens", 0)
    fp = obj.get("fingerprint_sha256", "")
    assert tokens >= CACHE_THRESHOLD, f"Token {tokens} sotto soglia {CACHE_THRESHOLD}"
    assert fp == expected_fp, f"Bundle drift rilevato: {fp} != {expected_fp}. Esegui './ecosystem cache build'."
    assert len(obj.get("canons", [])) >= 13, "Canoni incompleti"
    assert len(obj.get("agents", [])) >= 27, "Agenti e alias incompleti"
    assert len(obj.get("vademecum", [])) == 1, "Vademecum mancante"

    print(f"[PASS] ✔ Deserialization mean: {load_time:.3f} ms | Serialization mean: {dump_time:.3f} ms")
    print(f"[PASS] ✔ Tokens: {tokens:,} >= {CACHE_THRESHOLD:,} (+{tokens - CACHE_THRESHOLD:,} buffer)")
    print(f"[PASS] ✔ Fingerprint SHA-256 verified: {fp[:16]}...")
    return 0


if __name__ == "__main__":
    sys.exit(run_benchmark())

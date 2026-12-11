#!/usr/bin/env python3
"""Replay every finite Taylor proof from any working directory.

Requires Python 3 and python-flint. No network or external CAS is used.
Do not run with Python's -O option: assertions are proof checks.
"""
import json

import replay_taylor_certificates
from replay_third_taylor_certificates import verify as verify_thirds
from replay_quarter_taylor_certificates import verify as verify_quarters
from replay_fifth_taylor_certificates import verify as verify_fifths

if not __debug__:
    raise RuntimeError("Run without Python -O: assertions are proof checks.")


def main():
    replay_taylor_certificates.main()
    print(json.dumps(verify_thirds()))
    print(json.dumps(verify_quarters()))
    print(json.dumps(verify_fifths()))
    print(json.dumps({"all_taylor_replays": "PASS",
                      "base_cases": 920 + 166 + 188 + 1016,
                      "factorization_routine_used": False}))


if __name__ == "__main__":
    main()

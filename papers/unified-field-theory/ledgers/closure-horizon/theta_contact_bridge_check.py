#!/usr/bin/env python3
"""Finite receipt for the 18-to-548 central mirror contact bridge.

The receipt carries exactly the shared central C2 fiber.  It keeps the
nine-wheel position carrier, the 548-address carrier, and the coframe/spinor
central actions at their own typed addresses.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


UFT_V4_SHA256 = "ee0f8615701f84aa16f0b4235c0ee0684a7a3b17d84f85b658324649a530901f"
ROOT_TT_READ_SHA256 = "63ebed10ec26637246f68e41338de612420fd3e470181829d3a7d821f91239dc"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def residue(value: int, modulus: int) -> int:
    return value % modulus


def inversion(value: int, modulus: int) -> int:
    return residue(-value, modulus)


def bridge(value: int) -> int:
    """j : C18 -> C548, [m] |-> [274 m]."""
    return residue(274 * value, 548)


def parity(value: int) -> int:
    return residue(value, 2)


checks: list[dict[str, str]] = []


def check(identifier: str, condition: bool, detail: str) -> None:
    if condition is False:
        raise AssertionError(f"{identifier}: {detail}")
    checks.append({"id": identifier, "detail": detail, "status": "PASS"})


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--uft-source", type=Path, required=True)
    parser.add_argument("--root-tt-read", type=Path, required=True)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("Theta_Contact_Bridge_Receipt.json"),
    )
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()
    uft_source = args.uft_source.resolve()
    root_tt_read = args.root_tt_read.resolve()
    if uft_source.is_file() is False:
        raise FileNotFoundError(uft_source)
    if root_tt_read.is_file() is False:
        raise FileNotFoundError(root_tt_read)

    check("CUSTODY-01", sha256(uft_source) == UFT_V4_SHA256, "UFT v4.0 source SHA-256")
    check("CUSTODY-02", sha256(root_tt_read) == ROOT_TT_READ_SHA256, "Root-TT read SHA-256")

    c18 = tuple(range(18))
    c548 = tuple(range(548))
    fixed18 = tuple(value for value in c18 if inversion(value, 18) == value)
    fixed548 = tuple(value for value in c548 if inversion(value, 548) == value)

    check("CARRIER-01", fixed18 == (0, 9), "Fix(iota_18) = {0,9}")
    check("CARRIER-02", fixed548 == (0, 274), "Fix(iota_548) = {0,274}")
    check("CARRIER-03", __import__("math").gcd(18, 548) == 2, "gcd(18,548) = 2")
    check("CARRIER-04", __import__("math").gcd(9, 274) == 1, "gcd(9,274) = 1")

    check("BRIDGE-01", all(bridge(value + 18) == bridge(value) for value in range(548)), "bridge is well-defined on C18")
    check(
        "BRIDGE-02",
        all(bridge(left + right) == residue(bridge(left) + bridge(right), 548) for left in c18 for right in c18),
        "bridge is a group homomorphism",
    )
    check("BRIDGE-03", bridge(0) == 0 and bridge(9) == 274, "central fixed pair maps pointwise")
    check("BRIDGE-04", {bridge(value) for value in c18} == {0, 274}, "image is the central C2")
    check(
        "BRIDGE-05",
        {value for value in c18 if bridge(value) == 0} == set(range(0, 18, 2)),
        "kernel is the order-nine even subgroup",
    )
    check(
        "BRIDGE-06",
        tuple(bridge(value) for value in fixed18) == fixed548,
        "bridge restricts to Fix(iota_18) ~= Fix(iota_548)",
    )
    check(
        "BRIDGE-07",
        all(bridge(inversion(value, 18)) == inversion(bridge(value), 548) for value in c18),
        "bridge intertwines inversion",
    )
    check(
        "BRIDGE-08",
        all(residue(bridge(value), 274) == 0 for value in c18),
        "the 274-quotient receives the central fiber as zero",
    )
    check(
        "BRIDGE-09",
        all(bridge(value) == 274 * parity(value) for value in c18),
        "bridge carries the finite sign character into the central time-address fiber",
    )
    check(
        "BRIDGE-10",
        all(bridge(value + 9) == residue(bridge(value) + 274, 548) for value in c18),
        "the ninth oriented step flips the central time-address fiber",
    )
    wrong_coefficient = lambda value: residue(137 * value, 548)
    check("MUT-01", wrong_coefficient(18) != wrong_coefficient(0), "a changed bridge coefficient loses C18 descent")
    wrong_central = lambda value: residue(273 * value, 548)
    check("MUT-02", wrong_central(9) != 274, "a changed central coefficient loses the fixed-pair image")

    hom_generators = tuple(value for value in c548 if residue(18 * value, 548) == 0)
    check("CLASSIFY-01", hom_generators == (0, 274), "Hom(C18,C548) has zero and central-image generator maps")
    check("CLASSIFY-02", tuple(bridge(value) for value in range(2)) == (0, 274), "bridge is the nonzero generator map")

    section18 = lambda value: residue(10 * value, 18)
    check("EXTENSION-01", all(residue(section18(value), 9) == residue(value, 9) for value in range(9)), "C18 -> C9 has an explicit section")
    check(
        "EXTENSION-02",
        all(section18(left + right) == residue(section18(left) + section18(right), 18) for left in range(9) for right in range(9)),
        "the C18 section is a homomorphism",
    )
    check("MUT-03", residue(9 * 1, 18) != 0, "the raw one-lift fails the order-nine section relation")
    section548_generators = tuple(
        value
        for value in c548
        if residue(value, 274) == 1 and residue(274 * value, 548) == 0
    )
    check("EXTENSION-03", len(section548_generators) == 0, "C548 -> C274 has no group-homomorphic section")
    check("MUT-04", residue(274 * 1, 548) != 0, "the raw one-lift fails the C274 section relation")

    check(
        "THETA-01",
        all(parity(value + 9) == residue(parity(value) + 1, 2) for value in c18),
        "central wheel shift changes the finite parity tag",
    )
    check(
        "THETA-02",
        all(inversion(bridge(value), 548) == bridge(value) for value in c18),
        "every bridged value is a mirror-fixed time-address point",
    )
    check(
        "THETA-03",
        all(bridge(value) == bridge(residue(value, 18)) for value in range(-36, 37)),
        "bridge has 18-periodic occurrence label input",
    )

    receipt = {
        "receipt_type": "Theta central mirror contact bridge",
        "sources": {
            "uft_v4": {"path": str(uft_source), "sha256": sha256(uft_source)},
            "root_tt_read": {"path": str(root_tt_read), "sha256": sha256(root_tt_read)},
        },
        "checker": {
            "path": str(Path(__file__).resolve()),
            "sha256": sha256(Path(__file__).resolve()),
            "arithmetic": "exact finite integer arithmetic",
        },
        "carrier": {
            "polarization_lift": "C18 = Z/18",
            "time_address": "C548 = Z/548",
            "bridge": "j([m]) = [274m]",
            "image": [0, 274],
            "kernel": [0, 2, 4, 6, 8, 10, 12, 14, 16],
        },
        "scope": [
            "central mirror fiber and inversion-compatible contact bridge",
            "C18 nine-wheel position and C548 general time-address content retain separate carriers",
            "coframe central return and spinor central lift retain separate operator addresses",
            "the O-14 payload and physical state map remain future interface packets",
        ],
        "checks": checks,
        "summary": {"pass": len(checks), "fail": 0},
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"THETA_CONTACT_BRIDGE PASS={len(checks)} FAIL=0")
    print(f"RECEIPT={args.out.resolve()}")


if __name__ == "__main__":
    main()

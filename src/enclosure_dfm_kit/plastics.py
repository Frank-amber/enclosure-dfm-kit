"""Injection-molding draft offset and cantilever snap-fit strain calculators."""

from __future__ import annotations

import math
from typing import Dict

PLASTIC_MATERIALS: Dict[str, Dict[str, float]] = {
    "ABS": {"modulus_mpa": 2200.0, "allowable_strain": 0.025},
    "PC": {"modulus_mpa": 2400.0, "allowable_strain": 0.040},
    "PC_ABS": {"modulus_mpa": 2300.0, "allowable_strain": 0.030},
    "PA66_GF30": {"modulus_mpa": 8500.0, "allowable_strain": 0.015},
    "POM": {"modulus_mpa": 2800.0, "allowable_strain": 0.035},
}


def calc_draft_offset(wall_height_mm: float, draft_angle_deg: float) -> Dict[str, float]:
    if wall_height_mm <= 0 or not (0.0 < draft_angle_deg < 45.0):
        raise ValueError("wall_height_mm must be > 0 and draft_angle_deg in (0, 45)")
    offset = wall_height_mm * math.tan(math.radians(draft_angle_deg))
    return {
        "wall_height_mm": round(wall_height_mm, 3),
        "draft_angle_deg": round(draft_angle_deg, 3),
        "single_side_offset_mm": round(offset, 4),
        "both_sides_total_mm": round(offset * 2.0, 4),
    }


def check_cantilever_snapfit(
    length_mm: float,
    thickness_mm: float,
    width_mm: float,
    deflection_mm: float,
    material: str = "PC_ABS",
    tapered: bool = True,
) -> Dict[str, object]:
    if min(length_mm, thickness_mm, width_mm, deflection_mm) <= 0:
        raise ValueError("Snap-fit dimensions and deflection must be > 0")
    key = material.upper()
    if key not in PLASTIC_MATERIALS:
        raise ValueError(f"Unknown material '{material}'. Choose from: {list(PLASTIC_MATERIALS)}")
    props = PLASTIC_MATERIALS[key]
    k_strain = 1.09 if tapered else 1.5
    max_strain = (k_strain * thickness_mm * deflection_mm) / (length_mm ** 2)
    allowable = props["allowable_strain"]
    safety_factor = allowable / max_strain if max_strain > 0 else float("inf")
    force_n = (props["modulus_mpa"] * width_mm * (thickness_mm ** 3) * deflection_mm) / (4.0 * (length_mm ** 3))
    return {
        "material": key,
        "tapered": tapered,
        "max_strain_pct": round(max_strain * 100.0, 3),
        "allowable_strain_pct": round(allowable * 100.0, 3),
        "safety_factor": round(safety_factor, 2),
        "deflection_force_n": round(force_n, 2),
        "pass": max_strain <= allowable,
    }

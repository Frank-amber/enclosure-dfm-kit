"""IP67 static face-seal O-ring gland compression and fill ratio validator."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class ORingCheckResult:
    compression_pct: float
    gland_fill_pct: float
    compression_ok: bool
    gland_fill_ok: bool
    overall_pass: bool
    notes: str

    def to_dict(self) -> Dict[str, object]:
        return {
            "compression_pct": round(self.compression_pct, 2),
            "gland_fill_pct": round(self.gland_fill_pct, 2),
            "compression_ok": self.compression_ok,
            "gland_fill_ok": self.gland_fill_ok,
            "overall_pass": self.overall_pass,
            "notes": self.notes,
        }


def check_oring_gland(
    cord_diameter_mm: float,
    groove_depth_mm: float,
    groove_width_mm: float,
    min_comp_pct: float = 15.0,
    max_comp_pct: float = 30.0,
    max_fill_pct: float = 85.0,
) -> ORingCheckResult:
    if min(cord_diameter_mm, groove_depth_mm, groove_width_mm) <= 0:
        raise ValueError("All O-ring and groove dimensions must be > 0")
    compression_pct = ((cord_diameter_mm - groove_depth_mm) / cord_diameter_mm) * 100.0
    oring_area = math.pi * ((cord_diameter_mm / 2.0) ** 2)
    groove_area = groove_depth_mm * groove_width_mm
    fill_pct = (oring_area / groove_area) * 100.0

    comp_ok = min_comp_pct <= compression_pct <= max_comp_pct
    fill_ok = 55.0 <= fill_pct <= max_fill_pct
    overall = comp_ok and fill_ok

    issues = []
    if not comp_ok:
        issues.append(f"compression {compression_pct:.1f}% outside [{min_comp_pct}%, {max_comp_pct}%]")
    if not fill_ok:
        issues.append(f"gland fill {fill_pct:.1f}% outside [55%, {max_fill_pct}%]")
    notes = "PASS: Meets static IP67 gland targets." if overall else "FAIL: " + "; ".join(issues)

    return ORingCheckResult(
        compression_pct=compression_pct,
        gland_fill_pct=fill_pct,
        compression_ok=comp_ok,
        gland_fill_ok=fill_ok,
        overall_pass=overall,
        notes=notes,
    )

"""IPC-2221 PCB copper trace width and voltage clearance estimator."""

from __future__ import annotations

from typing import Dict


def ipc2221_trace_width_mm(
    current_a: float,
    temp_rise_c: float = 20.0,
    copper_oz: float = 2.0,
    internal: bool = False,
) -> Dict[str, float]:
    """Calculate minimum copper trace width (mm) per IPC-2221 empirical formula."""
    if min(current_a, temp_rise_c, copper_oz) <= 0:
        raise ValueError("current_a, temp_rise_c, and copper_oz must be > 0")
    k = 0.024 if internal else 0.048
    area_sq_mils = (current_a / (k * (temp_rise_c ** 0.44))) ** (1.0 / 0.725)
    thickness_mils = copper_oz * 1.378
    width_mils = area_sq_mils / thickness_mils
    width_mm = width_mils * 0.0254
    return {
        "current_a": round(current_a, 2),
        "temp_rise_c": round(temp_rise_c, 1),
        "copper_oz": round(copper_oz, 2),
        "layer": "internal" if internal else "external",
        "width_mils": round(width_mils, 2),
        "width_mm": round(width_mm, 3),
    }


def min_clearance_mm(peak_voltage_v: float, coated: bool = True) -> float:
    """Reference IPC-2221B Table 6-1 external conductor spacing (mm)."""
    if peak_voltage_v < 0:
        raise ValueError("peak_voltage_v must be >= 0")
    if coated:
        if peak_voltage_v <= 15:
            return 0.05
        if peak_voltage_v <= 30:
            return 0.05
        if peak_voltage_v <= 50:
            return 0.13
        if peak_voltage_v <= 100:
            return 0.13
        if peak_voltage_v <= 150:
            return 0.40
        if peak_voltage_v <= 300:
            return 0.40
        if peak_voltage_v <= 500:
            return 0.80
        return round(0.80 + 0.00305 * (peak_voltage_v - 500.0), 3)
    if peak_voltage_v <= 15:
        return 0.10
    if peak_voltage_v <= 30:
        return 0.10
    if peak_voltage_v <= 50:
        return 0.60
    if peak_voltage_v <= 100:
        return 0.60
    if peak_voltage_v <= 150:
        return 0.60
    if peak_voltage_v <= 300:
        return 1.25
    if peak_voltage_v <= 500:
        return 2.50
    return round(2.50 + 0.005 * (peak_voltage_v - 500.0), 3)

"""Command-line interface for enclosure-dfm-kit."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from enclosure_dfm_kit import (
    __version__,
    calc_draft_offset,
    check_cantilever_snapfit,
    check_oring_gland,
    ipc2221_trace_width_mm,
    min_clearance_mm,
)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(prog="dfm-kit", description="Mechanical & PCB DFM engineering CLI")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_or = sub.add_parser("oring", help="Validate static IP67 O-ring gland")
    p_or.add_argument("--cord", type=float, required=True)
    p_or.add_argument("--depth", type=float, required=True)
    p_or.add_argument("--width", type=float, required=True)

    p_dr = sub.add_parser("draft", help="Calculate mold draft offset")
    p_dr.add_argument("--height", type=float, required=True)
    p_dr.add_argument("--angle", type=float, default=1.5)

    p_sf = sub.add_parser("snapfit", help="Check cantilever snap-fit strain")
    p_sf.add_argument("--length", type=float, required=True)
    p_sf.add_argument("--thickness", type=float, required=True)
    p_sf.add_argument("--width", type=float, required=True)
    p_sf.add_argument("--deflection", type=float, required=True)
    p_sf.add_argument("--material", default="PC_ABS")
    p_sf.add_argument("--uniform", action="store_true")

    p_pcb = sub.add_parser("pcb", help="IPC-2221 trace width and voltage clearance")
    p_pcb.add_argument("--current", type=float, required=True)
    p_pcb.add_argument("--rise", type=float, default=20.0)
    p_pcb.add_argument("--oz", type=float, default=2.0)
    p_pcb.add_argument("--internal", action="store_true")
    p_pcb.add_argument("--voltage", type=float, default=540.0)

    args = parser.parse_args(argv)
    if args.cmd == "oring":
        res = check_oring_gland(args.cord, args.depth, args.width)
        print(json.dumps(res.to_dict(), indent=2))
        return 0 if res.overall_pass else 2
    if args.cmd == "draft":
        print(json.dumps(calc_draft_offset(args.height, args.angle), indent=2))
        return 0
    if args.cmd == "snapfit":
        res = check_cantilever_snapfit(args.length, args.thickness, args.width, args.deflection, args.material, not args.uniform)
        print(json.dumps(res, indent=2))
        return 0 if res["pass"] else 2
    if args.cmd == "pcb":
        out = ipc2221_trace_width_mm(args.current, args.rise, args.oz, args.internal)
        out["min_clearance_coated_mm"] = min_clearance_mm(args.voltage, coated=True)
        out["min_clearance_uncoated_mm"] = min_clearance_mm(args.voltage, coated=False)
        print(json.dumps(out, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())

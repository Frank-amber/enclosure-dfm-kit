"""enclosure_dfm_kit - Mechanical, IP67 sealing, plastics, and IPC-2221 PCB DFM toolkit."""

from enclosure_dfm_kit.pcb_clearance import ipc2221_trace_width_mm, min_clearance_mm
from enclosure_dfm_kit.plastics import PLASTIC_MATERIALS, calc_draft_offset, check_cantilever_snapfit
from enclosure_dfm_kit.sealing import ORingCheckResult, check_oring_gland

__version__ = "0.1.0"
__all__ = [
    "__version__",
    "ORingCheckResult",
    "check_oring_gland",
    "PLASTIC_MATERIALS",
    "calc_draft_offset",
    "check_cantilever_snapfit",
    "ipc2221_trace_width_mm",
    "min_clearance_mm",
]

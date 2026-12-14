import io
import json
import unittest
from contextlib import redirect_stdout

from enclosure_dfm_kit import (
    calc_draft_offset,
    check_cantilever_snapfit,
    check_oring_gland,
    ipc2221_trace_width_mm,
    min_clearance_mm,
)
from enclosure_dfm_kit.cli import main


class TestEnclosureDfmKit(unittest.TestCase):
    def test_oring_pass_and_fail(self):
        self.assertTrue(check_oring_gland(2.5, 1.95, 3.4).overall_pass)
        self.assertFalse(check_oring_gland(3.0, 2.2, 3.2).overall_pass)

    def test_draft_and_snapfit(self):
        self.assertAlmostEqual(calc_draft_offset(40.0, 1.5)["single_side_offset_mm"], 1.0474, places=3)
        self.assertTrue(check_cantilever_snapfit(16.0, 1.8, 6.0, 2.0, "PC_ABS")["pass"])
        self.assertFalse(check_cantilever_snapfit(6.0, 2.5, 6.0, 2.5, "PA66_GF30", tapered=False)["pass"])

    def test_pcb_trace_and_clearance(self):
        ext = ipc2221_trace_width_mm(current_a=10.0, temp_rise_c=20.0, copper_oz=2.0, internal=False)
        intl = ipc2221_trace_width_mm(current_a=10.0, temp_rise_c=20.0, copper_oz=2.0, internal=True)
        self.assertGreater(intl["width_mm"], ext["width_mm"])
        self.assertGreater(min_clearance_mm(600.0, coated=False), min_clearance_mm(600.0, coated=True))

    def test_cli(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["pcb", "--current", "10", "--oz", "2", "--voltage", "600"])
        self.assertEqual(code, 0)
        data = json.loads(buf.getvalue())
        self.assertGreater(data["width_mm"], 2.0)


if __name__ == "__main__":
    unittest.main()

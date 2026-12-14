# enclosure-dfm-kit

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](pyproject.toml)

Zero-dependency Python DFM calculator CLI for **industrial hardware enclosures** and **power-electronics PCBs**:

- **IP67 O-ring static gland check**: Compression ratio (%) and gland fill ratio (%) validation.
- **Injection-molding draft & snap-fit**: Draft offset calculation and cantilever snap-fit bending strain & mating force check (ABS, PC, PC/ABS, PA66-GF30, POM).
- **IPC-2221 PCB sizing**: External/internal copper trace width and voltage clearance estimates.

## Quick Start

```bash
pip install -e .
dfm-kit oring --cord 2.5 --depth 1.95 --width 3.4
dfm-kit draft --height 40 --angle 1.5
dfm-kit snapfit --length 16 --thickness 1.8 --width 6 --deflection 2.0 --material PC_ABS
dfm-kit pcb --current 15 --rise 20 --oz 2 --voltage 600
```

## Testing

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Related Projects

Part of the [Frank-amber/bsp](https://github.com/Frank-amber/bsp) open-source engineering suite.

## License

MIT License — see [LICENSE](LICENSE).

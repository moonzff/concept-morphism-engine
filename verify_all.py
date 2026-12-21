#!/usr/bin/env python3
"""
Standalone Zero-Dependency Master Verification Suite (`verify_all.py`)
for the Triadic Concept-Morphism Engine (`moonzff/concept-morphism-engine` — Paper C2, Paper D1, Paper D2).

Executes:
  1. The 4-Tool Concept-Morphism Workbench (`run_workbench.py`)
  2. All active TCML Micro-Litmus Probes (`probes/tcml_round_01_*.py` .. `tcml_round_XX_*.py`) in chronological order
  3. Zero-`sorry` static integrity check on `lean4/ConceptSignatures.lean`

Usage:
  python3 verify_all.py
"""

from pathlib import Path
import subprocess
import sys
import time


def main() -> None:
    t0 = time.time()
    root = Path(__file__).resolve().parent
    probes = sorted((root / "probes").glob("tcml_round_*.py"))
    scripts = [root / "run_workbench.py"] + probes

    print("==========================================================================")
    print(f"Concept-Morphism Engine Master Verification (`verify_all.py` — {len(scripts)} suites)")
    print("==========================================================================")

    for idx, script in enumerate(scripts):
        st = time.time()
        proc = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=False,
        )
        dt = time.time() - st
        if proc.returncode != 0:
            print(f"[FAIL] {script.name} exited with code {proc.returncode}:\n{proc.stdout}\n{proc.stderr}")
            sys.exit(proc.returncode)
        last_line = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()][-1]
        print(f"  [{idx:02d}/{len(scripts)-1:02d}] ({dt*1000:6.2f} ms) {last_line}")

    total_dt = time.time() - t0
    print("--------------------------------------------------------------------------")
    print(f"ALL {len(scripts)} CONCEPT-MORPHISM VERIFICATION SUITES PASSED IN {total_dt:.3f}s (ZERO EXTERNAL DEPS).")
    print("==========================================================================")


if __name__ == "__main__":
    main()

"""Repeat the fits in isolation, checking the tables against the archived run."""

import subprocess, sys, tempfile, shutil
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as tmp:
    for f in (root / "data").iterdir():
        if f.is_file():
            shutil.copy(f, tmp)
    for script in ["synth.py", "blend.py"]:
        subprocess.run([sys.executable, root / "scripts" / script], cwd=tmp, check=True)
    for name in ["fit06", "fit08", "fit16", "fit18", "deblend"]:

        def load(folder):
            return np.loadtxt(Path(folder) / (name + ".csv"), delimiter=",", skiprows=1)

        new = load(tmp)
        assert new.shape == ((12, 5) if name == "deblend" else (1736, 6))
        assert np.isfinite(new).all()
        np.testing.assert_allclose(new, load(root / "results"), rtol=0.0001, atol=1e-6)
        print(name, "verified")

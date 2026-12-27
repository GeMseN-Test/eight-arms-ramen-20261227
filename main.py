#!/usr/bin/env python3
"""Eight Arms, Zero Drops - salin gambar final ke folder output grader.

Gambarnya sudah jadi dan disetujui: gurita koki oranye menangkap mangkuk
ramen yang hampir jatuh, sementara lengan lainnya tetap masak dan
menyajikan. Program ini cuma mengantar gambar itu apa adanya, byte demi
byte, tanpa mengubah isinya sama sekali.
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Gate bounty: gambar utuh maksimal 1 MiB. Cek sebelum menyalin
    # supaya kegagalan kelihatan jelas, bukan diam-diam lolos.
    size = source.stat().st_size
    if size == 0 or size > 1024 * 1024:
        raise ValueError(f"entry.jpg size {size} di luar batas gate")

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    # Hanya file salinannya yang diatur modenya, folder output tidak
    # pernah disentuh chmod/rm.
    destination.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

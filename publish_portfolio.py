"""Restore the reviewed standalone pages after Quarto renders the archive."""
import gzip
from pathlib import Path

root = Path(__file__).resolve().parent
output = root / "_site"
output.mkdir(exist_ok=True)
parts = sorted((root / "portfolio/release").glob("site.gz.*"))
home = gzip.decompress(b"".join(p.read_bytes() for p in parts))
paper = home.replace("Luke Lawrence — Mathematics & Software".encode(),
                     "The Intrinsic Nature of Curvature — Luke Lawrence".encode(), 1)
paper = paper.replace(b"'popstate',route);route()", b"'popstate',route);show(3)")
(output / "index.html").write_bytes(home)
(output / "Curvature.html").write_bytes(paper)

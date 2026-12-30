"""Restore the reviewed standalone pages after Quarto renders the archive."""
import gzip
import re
from pathlib import Path

root = Path(__file__).resolve().parent
output = root / "_site"
output.mkdir(exist_ok=True)
parts = sorted((root / "portfolio/release").glob("site.gz.*"))
home = gzip.decompress(b"".join(p.read_bytes() for p in parts))
# Keep the public PDF independent of the archived page assets.
resume = (root / "portfolio" / "Resume_Luke.pdf").read_bytes()
(output / "Resume_Luke.pdf").write_bytes(resume)
home = re.sub(rb'"Resume_Luke": "[A-Za-z0-9+/=]+", ?', b'', home, count=1)
home = home.replace(b"pdf('Resume_Luke')", b"'Resume_Luke.pdf'")
paper = home.replace("Luke Lawrence — Mathematics & Software".encode(),
                     "The Intrinsic Nature of Curvature — Luke Lawrence".encode(), 1)
paper = paper.replace(b"'popstate',route);route()", b"'popstate',route);show(3)")
(output / "index.html").write_bytes(home)
(output / "Curvature.html").write_bytes(paper)

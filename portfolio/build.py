from pathlib import Path
from base64 import b64encode
import json
d=Path(__file__).resolve().parent
paths=[d/'Resume_Luke.pdf',d/'The_Intrinsic_Nature_of_Curvature.pdf',d.parent/'research/files/poster-hyperbolicity.pdf']
if not paths[1].exists():
    paths[1].write_bytes(b"".join(p.read_bytes() for p in sorted((d/"release").glob("paper.pdf.*"))))
paths+=sorted((d.parent/'projects/images').glob('*.png'))
paths+=sorted((d/'manuscript/figures').glob('*.png'))
assets={p.stem:b64encode(p.read_bytes()).decode() for p in paths}
import fitz  # PyMuPDF for offline, browser-independent page previews
for key,path,width in [('paper', paths[1], 1280), ('poster', paths[2], 2600)]:
    with fitz.open(path) as doc:
        assets[key]=[]
        for page in doc:
            scale=width/page.rect.width
            pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale))
            assets[key].append(b64encode(pix.tobytes("jpeg",jpg_quality=88)).decode())
from manuscript import convert
article=convert()
out=(d/'template.html').read_text().replace('<!--ARTICLE-->',article).replace('/*DATA*/{}',json.dumps(assets))
(d/'index.html').write_text(out)

(d/'Curvature.html').write_text(out.replace("window.addEventListener('popstate',route);route()", "window.addEventListener('popstate',route);show(3)").replace('Luke Lawrence — Mathematics & Software','The Intrinsic Nature of Curvature — Luke Lawrence'))

# Refresh the compressed release used by the Quarto post-render hook.
import gzip
release = d / "release"
release.mkdir(exist_ok=True)
for prefix, data in [("site.gz", gzip.compress(out.encode(), mtime=0)), ("paper.pdf", paths[1].read_bytes())]:
    for old in release.glob(prefix + ".*"):
        old.unlink()
    for i, start in enumerate(range(0, len(data), 290000)):
        suffix = chr(97 + i // 26) + chr(97 + i % 26)
        (release / (prefix + "." + suffix)).write_bytes(data[start:start+290000])

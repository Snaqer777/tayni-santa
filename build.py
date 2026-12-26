#!/usr/bin/env python3
"""Build a fully self-contained gift page; no network is required to view it."""
import base64
from io import BytesIO
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent

def data_uri(path, size, quality):
    with Image.open(path) as source:
        image = source.convert('RGB')
        image.thumbnail(size, Image.Resampling.LANCZOS)
        buffer = BytesIO()
        image.save(buffer, 'JPEG', quality=quality, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(buffer.getvalue()).decode('ascii')

html = (ROOT / 'src/template.html').read_text(encoding='utf-8')
html = html.replace('__HERO__', data_uri(ROOT / 'assets/cold-hero.jpg', (1400, 452), 73))
html = html.replace('__COVER__', data_uri(ROOT / 'assets/cold-header.jpg', (460, 215), 82))
(ROOT / 'index.html').write_text(html, encoding='utf-8')
print(f'Built index.html ({(ROOT / "index.html").stat().st_size:,} bytes)')

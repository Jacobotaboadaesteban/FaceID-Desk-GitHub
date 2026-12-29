"""Generate an illustrative diagram from the offline numerical helpers."""
from pathlib import Path
import sys
import math
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from jtaboad.metrics import cos, eye_aspect_ratio

reference = [1., 0.]
sample_a = [3., 1.]
sample_b = [0., 1.]
scores = [cos(reference, sample_a), cos(reference, sample_b)]
open_eye = [(0, 0), (1, 1), (3, 1), (4, 0), (3, -1), (1, -1)]
closed_eye = [(0, 0), (1, 0), (3, 0), (4, 0), (3, 0), (1, 0)]
ears = [eye_aspect_ratio(pts) for pts in [open_eye, closed_eye]]
assert math.isclose(scores[0], 3 / math.sqrt(10))
assert scores[1] == 0
assert ears == [0.5, 0]
def eye(pts, x, y):
    coords = [(x + p[0]*33, y - p[1]*33) for p in pts]
    poly = " ".join(f"{a},{b}" for a,b in coords)
    return f'<polygon points="{poly}" fill="none" stroke="#90cdbc" stroke-width="2.5"/>' + "".join(
        f'<circle cx="{a}" cy="{b}" r="5" fill="#b9ecd9"/>' for a,b in coords
    )
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="498" viewBox="0 0 1200 498" role="img" aria-labelledby="title">
<title id="title">FaceID-Desk offline numerical example. Cosine similarities {scores[0]:.3f} and {scores[1]:.3f}; eye aspect ratios {ears[0]:.2f} and {ears[1]:.2f}. Synthetic geometry, no face data or performance claim.</title>
<rect width="1200" height="498" rx="18" fill="#0c1521"/>
<g font-family="system-ui, Arial, sans-serif">
<text x="34" y="46" font-size="17" font-weight="700" fill="#76d4b8" letter-spacing="2">FACEID-DESK    /    OFFLINE DEMO</text>
<text x="34" y="82" font-size="30" font-weight="700" fill="#f3f8fa">From geometry to verification signals</text>
<text x="1165" y="46" text-anchor="end" font-size="14" fill="#abbccd">Synthetic examples · no biometric data</text>
<rect x="28" y="112" width="560" height="340" rx="14" fill="#152331" stroke="#314458"/>
<rect x="612" y="112" width="560" height="340" rx="14" fill="#152331" stroke="#314458"/>
<text x="54" y="152" fill="#e1ecf5" font-size="22" font-weight="700">1. Compare directions</text>
<text x="54" y="183" fill="#9ab0c1" font-size="16">Cosine similarity of synthetic vectors</text>
<g stroke="#354d5e" fill="none"><path d="M75 354H309M92 375V215"/><path d="M92 314H309M92 274H309M142 215V354M192 215V354M242 215V354M292 215V354" opacity=".7"/></g>
<defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#80d5b9"/></marker><marker id="b" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#f2bc76"/></marker><marker id="c" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#96a9dc"/></marker></defs>
<path d="M92 354H281" stroke="#80d5b9" stroke-width="3" marker-end="url(#a)"/>
<path d="M92 354L269 295" stroke="#f2bc76" stroke-width="3" marker-end="url(#b)"/>
<path d="M92 354V222" stroke="#96a9dc" stroke-width="3" marker-end="url(#c)"/>
<circle cx="92" cy="354" r="4" fill="#e1ecf5"/>
<text x="284" y="374" fill="#80d5b9" font-size="14">Reference</text>
<text x="274" y="285" fill="#f2bc76" font-size="14">A</text>
<text x="101" y="224" fill="#96a9dc" font-size="14">B</text>
<text x="341" y="243" fill="#f2bc76" font-size="15">Sample A</text>
<text x="341" y="283" fill="#f4f8fa" font-size="37" font-weight="700">{scores[0]:.3f}</text>
<text x="341" y="321" fill="#96a9dc" font-size="15">Sample B</text>
<text x="341" y="361" fill="#f4f8fa" font-size="37" font-weight="700">{scores[1]:.3f}</text>
<text x="54" y="422" fill="#9ab0c1" font-size="15">Computed by cos() using NumPy.</text>
<text x="638" y="152" fill="#e1ecf5" font-size="22" font-weight="700">2. Measure eye geometry</text>
<text x="638" y="183" fill="#9ab0c1" font-size="16">Eye aspect ratio from six synthetic points</text>
<rect x="638" y="206" width="508" height="91" rx="10" fill="#1e3341"/>
{eye(open_eye, 676, 251)}
<text x="847" y="243" fill="#b6c8d6" font-size="16">Open geometry</text>
<text x="847" y="276" fill="#b9ecd9" font-size="27" font-weight="700">{ears[0]:.2f}</text>
<path d="M676 251H808M709 218V284M775 218V284" stroke="#6b8494" stroke-dasharray="3 4"/>
<rect x="638" y="308" width="508" height="80" rx="10" fill="#1e3341"/>
{eye(closed_eye, 676, 348)}
<text x="847" y="340" fill="#b6c8d6" font-size="16">Closed geometry</text>
<text x="847" y="373" fill="#b9ecd9" font-size="27" font-weight="700">{ears[1]:.2f}</text>
<text x="638" y="422" fill="#9ab0c1" font-size="15">Computed by eye_aspect_ratio().</text>
<text x="34" y="480" fill="#93aabb" font-size="14">Illustration of the prototype's numerical methods. No webcam, model inference, identity match, or accuracy evaluation.</text>
</g></svg>'''
Path(__file__).with_name("offline-demo.svg").write_text(svg, encoding="utf-8")

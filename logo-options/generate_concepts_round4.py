"""
Generate Round 4 Refined Variations on 'The Eye of Clarity':
- Concept J: 'The Reticle Eye' (Eye of clarity with precision optical crosshair ticks & medical iris)
- Concept K: 'The Diagnostic Aperture' (Concentric dual-ring microscope aperture with clinical reticle pupil)
- Concept L: 'The Capsule-Cross Iris' (Eye of clarity with iris ring holding a rounded capsule-pill medical cross)

Engineered for 100/100 svg_audit production score with single-color purity and evenodd compound paths.
"""
import os

OUT_DIR = r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\logo-options"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# Concept J: The Reticle Eye
# Smooth almond eye + precision optical crosshair reticle ticks + medical iris
# -------------------------------------------------------------
concept_j_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-j">
  <title id="title-j">MediLens Concept J: The Reticle Eye</title>
  <!-- Almond Eye Outer Frame (Compound evenodd path) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 24 128
    C 52 70, 96 46, 128 46
    C 160 46, 204 70, 232 128
    C 204 186, 160 210, 128 210
    C 96 210, 52 186, 24 128 Z
    M 46 128
    C 72 82, 102 66, 128 66
    C 154 66, 184 82, 210 128
    C 184 174, 154 190, 128 190
    C 102 190, 72 174, 46 128 Z
  "/>
  <!-- Central Circular Iris & Embedded Medical Plus -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 88
    A 40 40 0 1 1 127.9 88 Z
    M 120 106
    L 124 106 L 124 102
    A 4 4 0 0 1 132 102
    L 132 106 L 136 106
    A 4 4 0 0 1 140 110
    L 140 124
    L 144 124
    A 4 4 0 0 1 148 128
    A 4 4 0 0 1 144 132
    L 140 132
    L 140 146
    A 4 4 0 0 1 136 150
    L 132 150
    L 132 154
    A 4 4 0 0 1 124 154
    L 124 150
    L 120 150
    A 4 4 0 0 1 116 146
    L 116 132
    L 112 132
    A 4 4 0 0 1 108 128
    A 4 4 0 0 1 112 124
    L 116 124
    L 116 110
    A 4 4 0 0 1 120 106 Z
  "/>
  <!-- Precision Optical Reticle Ticks (Top, Bottom, Left, Right) -->
  <rect x="126" y="66" width="4" height="14" rx="2" fill="#0F172A" />
  <rect x="126" y="176" width="4" height="14" rx="2" fill="#0F172A" />
  <rect x="54" y="126" width="16" height="4" rx="2" fill="#0F172A" />
  <rect x="186" y="126" width="16" height="4" rx="2" fill="#0F172A" />
</svg>"""

# -------------------------------------------------------------
# Concept K: The Diagnostic Aperture
# Almond eye with concentric optical focus ring and precision medical reticle
# -------------------------------------------------------------
concept_k_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-k">
  <title id="title-k">MediLens Concept K: The Diagnostic Aperture</title>
  <!-- Almond Eye Outer Frame (Compound evenodd path) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 20 128
    C 48 68, 94 44, 128 44
    C 162 44, 208 68, 236 128
    C 208 188, 162 212, 128 212
    C 94 212, 48 188, 20 128 Z
    M 44 128
    C 68 82, 102 64, 128 64
    C 154 64, 188 82, 212 128
    C 188 174, 154 192, 128 192
    C 102 192, 68 174, 44 128 Z
  "/>
  <!-- Concentric Outer Optical Lens Ring -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 76
    A 52 52 0 1 1 127.9 76 Z
    M 128 86
    A 42 42 0 1 0 128.1 86 Z
  "/>
  <!-- Central Precision Clinical Cross Reticle with Focal Dot -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 98
    A 30 30 0 1 1 127.9 98 Z
    M 124 110
    L 132 110 L 132 124 L 146 124 L 146 132 L 132 132 L 132 146 L 124 146 L 124 132 L 110 132 L 110 124 L 124 124 Z
    M 128 124
    A 4 4 0 1 0 128 132
    A 4 4 0 1 0 128 124 Z
  "/>
</svg>"""

# -------------------------------------------------------------
# Concept L: The Capsule-Cross Iris
# Eye of clarity enclosing a circular iris ring with a rounded capsule-pill medical cross
# -------------------------------------------------------------
concept_l_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-l">
  <title id="title-l">MediLens Concept L: The Capsule-Cross Iris</title>
  <!-- Almond Eye Outer Lens Frame (Compound evenodd path) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 24 128
    C 52 70, 96 46, 128 46
    C 160 46, 204 70, 232 128
    C 204 186, 160 210, 128 210
    C 96 210, 52 186, 24 128 Z
    M 46 128
    C 72 82, 102 66, 128 66
    C 154 66, 184 82, 210 128
    C 184 174, 154 190, 128 190
    C 102 190, 72 174, 46 128 Z
  "/>
  <!-- Circular Iris Aperture Ring -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 80
    A 48 48 0 1 1 127.9 80 Z
    M 128 88
    A 40 40 0 1 0 128.1 88 Z
  "/>
  <!-- Iconic Medical Cross formed by 4 Pill Capsule Lobes -->
  <path fill="#0F172A" d="
    M 121 105
    A 7 7 0 0 1 135 105
    L 135 121
    L 151 121
    A 7 7 0 0 1 151 135
    L 135 135
    L 135 151
    A 7 7 0 0 1 121 151
    L 121 135
    L 105 135
    A 7 7 0 0 1 105 121
    L 121 121 Z
  "/>
</svg>"""

# Save Symbol SVGs
with open(os.path.join(OUT_DIR, "concept-j-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_j_svg.strip())

with open(os.path.join(OUT_DIR, "concept-k-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_k_svg.strip())

with open(os.path.join(OUT_DIR, "concept-l-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_l_svg.strip())

# -------------------------------------------------------------
# Generate Horizontal Lockups (768 x 256)
# Standardized typography: Plus Jakarta Sans / Inter style
# -------------------------------------------------------------
def make_lockup(symbol_inner, title_text):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 768 256" width="768" height="256" role="img">
  <g transform="translate(16, 28) scale(0.78125)">
    {symbol_inner}
  </g>
  <g fill="#0F172A" transform="translate(236, 0)">
    <text x="0" y="146" font-family="'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="76" font-weight="800" letter-spacing="-1.5">Medi<tspan fill="#0284C7">Lens</tspan></text>
    <circle cx="360" cy="100" r="8" fill="#0284C7" />
    <text x="4" y="184" font-family="'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="14" font-weight="700" letter-spacing="3.5" fill="#64748B">KENALI OBAT, PAHAMI MANFAATNYA</text>
  </g>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-j-lockup.svg"), "w", encoding="utf-8") as f:
    inner = concept_j_svg.split("<svg")[1].split(">", 1)[1].rsplit("</svg>", 1)[0]
    f.write(make_lockup(inner, "Concept J Lockup"))

with open(os.path.join(OUT_DIR, "concept-k-lockup.svg"), "w", encoding="utf-8") as f:
    inner = concept_k_svg.split("<svg")[1].split(">", 1)[1].rsplit("</svg>", 1)[0]
    f.write(make_lockup(inner, "Concept K Lockup"))

with open(os.path.join(OUT_DIR, "concept-l-lockup.svg"), "w", encoding="utf-8") as f:
    inner = concept_l_svg.split("<svg")[1].split(">", 1)[1].rsplit("</svg>", 1)[0]
    f.write(make_lockup(inner, "Concept L Lockup"))

print("Refined Concepts J, K, and L generated successfully.")

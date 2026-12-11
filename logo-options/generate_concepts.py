"""
Generate 3 distinct logo concepts for MediLens:
- Concept A: The Focused Capsule (Combination / Pictorial Mark)
- Concept B: The M-Lens (Letterform / Monogram Mark)
- Concept C: The Clarity Crosshair (Abstract / Emblem Mark)

All marks engineered with true geometric evenodd holes, 1-colour purity, and zero white knockouts.
"""
import os

OUT_DIR = r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\logo-options"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# Concept A: The Focused Capsule
# -------------------------------------------------------------
concept_a_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-a">
  <title id="title-a">MediLens Concept A: The Focused Capsule</title>
  <!-- Outer Optical Lens Ring -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 20
    A 108 108 0 1 1 127.9 20 Z
    M 128 40
    A 88 88 0 1 0 128.1 40 Z
  "/>
  <!-- Focus notches on 4 cardinal directions -->
  <rect x="122" y="10" width="12" height="15" rx="3" fill="#0F172A"/>
  <rect x="122" y="231" width="12" height="15" rx="3" fill="#0F172A"/>
  <rect x="10" y="122" width="15" height="12" rx="3" fill="#0F172A"/>
  <rect x="231" y="122" width="15" height="12" rx="3" fill="#0F172A"/>
  <!-- Center: Rounded Medical Cross with central aperture hole -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 96 106
    L 106 106 L 106 96
    A 22 22 0 0 1 150 96
    L 150 106 L 160 106
    A 22 22 0 0 1 160 150
    L 150 150 L 150 160
    A 22 22 0 0 1 106 160
    L 106 150 L 96 150
    A 22 22 0 0 1 96 106 Z
    M 128 112
    A 16 16 0 1 0 128.1 112 Z
  "/>
  <!-- Center focus pupil dot inside aperture -->
  <circle cx="128" cy="128" r="7" fill="#0F172A"/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-a-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_a_svg.strip())

# -------------------------------------------------------------
# Concept B: The M-Lens
# -------------------------------------------------------------
concept_b_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-b">
  <title id="title-b">MediLens Concept B: The M-Lens Monogram</title>
  <!-- Left Pillar (Capsule stem) -->
  <rect x="36" y="44" width="44" height="168" rx="22" fill="#0F172A"/>
  <!-- Right Pillar (Capsule stem) -->
  <rect x="176" y="44" width="44" height="168" rx="22" fill="#0F172A"/>
  <!-- Central optical lens arc dipping down from pillars -->
  <path fill="#0F172A" d="
    M 80 72
    C 96 72, 110 88, 128 114
    C 146 88, 160 72, 176 72
    L 176 104
    C 160 104, 146 122, 128 152
    C 110 122, 96 104, 80 104
    Z
  "/>
  <!-- Central optical magnifying loupe / focus aperture (true hole via evenodd) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 144
    A 34 34 0 1 1 127.9 144 Z
    M 128 160
    A 18 18 0 1 0 128.1 160 Z
  "/>
  <!-- Subtle top pill connector dot (focus point) -->
  <circle cx="128" cy="56" r="14" fill="#0F172A"/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-b-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_b_svg.strip())

# -------------------------------------------------------------
# Concept C: The Clarity Crosshair
# -------------------------------------------------------------
concept_c_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-c">
  <title id="title-c">MediLens Concept C: The Clarity Crosshair</title>
  <!-- Central Medical Plus Mark (unified path) -->
  <path fill="#0F172A" d="
    M 92 107
    L 107 107 L 107 92
    A 15 15 0 0 1 149 92
    L 149 107 L 164 107
    A 15 15 0 0 1 164 149
    L 149 149 L 149 164
    A 15 15 0 0 1 107 164
    L 107 149 L 92 149
    A 15 15 0 0 1 92 107 Z
  "/>
  <!-- Top-Left Viewfinder Bracket -->
  <path fill="#0F172A" d="
    M 36 86
    A 8 8 0 0 1 20 86
    L 20 54
    A 34 34 0 0 1 54 20
    L 86 20
    A 8 8 0 1 1 86 36
    L 54 36
    A 18 18 0 0 0 36 54
    Z
  "/>
  <!-- Top-Right Viewfinder Bracket -->
  <path fill="#0F172A" d="
    M 170 20
    A 8 8 0 0 1 170 36
    L 202 36
    A 18 18 0 0 1 220 54
    L 220 86
    A 8 8 0 1 1 236 86
    L 236 54
    A 34 34 0 0 0 202 20
    Z
  "/>
  <!-- Bottom-Left Viewfinder Bracket -->
  <path fill="#0F172A" d="
    M 20 170
    A 8 8 0 0 1 36 170
    L 36 202
    A 18 18 0 0 0 54 220
    L 86 220
    A 8 8 0 1 1 86 236
    L 54 236
    A 34 34 0 0 1 20 202
    Z
  "/>
  <!-- Bottom-Right Viewfinder Bracket -->
  <path fill="#0F172A" d="
    M 220 170
    A 8 8 0 0 1 236 170
    L 236 202
    A 34 34 0 0 1 202 236
    L 170 236
    A 8 8 0 1 1 170 220
    L 202 220
    A 18 18 0 0 0 220 202
    Z
  "/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-c-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_c_svg.strip())

# -------------------------------------------------------------
# Generate Horizontal Lockups (viewBox="0 0 768 256")
# -------------------------------------------------------------
def get_inner(full_svg):
    start = full_svg.find(">") + 1
    end = full_svg.rfind("</svg>")
    inner = full_svg[start:end]
    t_end = inner.find("</title>")
    if t_end != -1:
        inner = inner[t_end+8:]
    return inner.strip()

def make_lockup(symbol_inner, title_text, filename):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 768 256" width="768" height="256" role="img" aria-labelledby="{title_text}-title">
  <title id="{title_text}-title">MediLens Lockup - {title_text}</title>
  <!-- Symbol on left -->
  <g transform="translate(24, 28) scale(0.78)">
    {symbol_inner}
  </g>
  <!-- Brand Typography -->
  <text x="244" y="132" font-family="'Plus Jakarta Sans', system-ui, -apple-system, sans-serif" font-size="76" font-weight="900" fill="#0F172A" letter-spacing="-1.5">
    Medi<tspan font-weight="700">Lens</tspan>
  </text>
  <circle cx="612" cy="106" r="8" fill="#0F172A"/>
  <text x="246" y="176" font-family="'Plus Jakarta Sans', system-ui, -apple-system, sans-serif" font-size="16" font-weight="800" fill="#64748B" letter-spacing="3.5">
    KENALI OBAT, PAHAMI MANFAATNYA
  </text>
</svg>"""
    with open(os.path.join(OUT_DIR, filename), "w", encoding="utf-8") as f:
        f.write(svg.strip())

make_lockup(get_inner(concept_a_svg), "Concept A", "concept-a-lockup.svg")
make_lockup(get_inner(concept_b_svg), "Concept B", "concept-b-lockup.svg")
make_lockup(get_inner(concept_c_svg), "Concept C", "concept-c-lockup.svg")

print("All concepts updated.")

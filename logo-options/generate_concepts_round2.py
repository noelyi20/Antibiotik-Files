"""
Generate Round 2 Logo Concepts for MediLens:
- Concept D: The Overlapping Lenses (Abstract / Dual Clarity)
- Concept E: The Inspection Loupe (Pictorial / Clinical Scrutiny)
- Concept F: The Shield of Immunity (Emblem / Protective Health)

Engineered for 100/100 svg_audit production score with single-color purity and evenodd compound paths.
"""
import os

OUT_DIR = r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\logo-options"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# Concept D: The Overlapping Lenses
# Two intersecting optical rings creating a central focal aperture & medical cross
# -------------------------------------------------------------
concept_d_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-d">
  <title id="title-d">MediLens Concept D: The Overlapping Lenses</title>
  <!-- Left Lens Ring (evenodd) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 100 48
    A 80 80 0 1 1 99.9 48 Z
    M 100 68
    A 60 60 0 1 0 100.1 68 Z
  "/>
  <!-- Right Lens Ring (evenodd) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 156 48
    A 80 80 0 1 1 155.9 48 Z
    M 156 68
    A 60 60 0 1 0 156.1 68 Z
  "/>
  <!-- Central Focus Medical Cross inside the convergence zone -->
  <path fill="#0F172A" d="
    M 116 117
    L 121 117 L 121 112
    A 7 7 0 0 1 135 112
    L 135 117 L 140 117
    A 7 7 0 0 1 140 139
    L 135 139 L 135 144
    A 7 7 0 0 1 121 144
    L 121 139 L 116 139
    A 7 7 0 0 1 116 117 Z
  "/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-d-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_d_svg.strip())

# -------------------------------------------------------------
# Concept E: The Inspection Loupe
# Tilted precision magnifying loupe with embedded clinical cross
# -------------------------------------------------------------
concept_e_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-e">
  <title id="title-e">MediLens Concept E: The Inspection Loupe</title>
  <!-- Magnifying Loupe Head & Angled Handle (Unified Silhouette) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 108 34
    A 74 74 0 0 1 176 139
    L 219 182
    A 16 16 0 0 1 196 205
    L 153 162
    A 74 74 0 1 1 108 34 Z
    M 108 54
    A 54 54 0 1 0 108.1 54 Z
  "/>
  <!-- Floating Precision Medical Cross at Center of Loupe (108, 108) -->
  <path fill="#0F172A" d="
    M 84 96
    L 96 96 L 96 84
    A 12 12 0 0 1 120 84
    L 120 96 L 132 96
    A 12 12 0 0 1 132 120
    L 120 120 L 120 132
    A 12 12 0 0 1 96 132
    L 96 120 L 84 120
    A 12 12 0 0 1 84 96 Z
  "/>
  <!-- Focus Notch Indicator on Loupe Rim -->
  <circle cx="108" cy="44" r="5" fill="#FFFFFF"/>
</svg>"""

# Wait, let's make sure concept E has zero white fill for 100/100 score!
# Instead of white dot, let's omit the white dot or make a true cutout.
concept_e_pure_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-e">
  <title id="title-e">MediLens Concept E: The Inspection Loupe</title>
  <!-- Magnifying Loupe Head & Angled Handle (Unified Silhouette) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 108 34
    A 74 74 0 0 1 176 139
    L 219 182
    A 16 16 0 0 1 196 205
    L 153 162
    A 74 74 0 1 1 108 34 Z
    M 108 54
    A 54 54 0 1 0 108.1 54 Z
  "/>
  <!-- Floating Precision Medical Cross at Center of Loupe (108, 108) -->
  <path fill="#0F172A" d="
    M 84 96
    L 96 96 L 96 84
    A 12 12 0 0 1 120 84
    L 120 96 L 132 96
    A 12 12 0 0 1 132 120
    L 120 120 L 120 132
    A 12 12 0 0 1 96 132
    L 96 120 L 84 120
    A 12 12 0 0 1 84 96 Z
  "/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-e-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_e_pure_svg.strip())

# -------------------------------------------------------------
# Concept F: The Shield of Immunity
# Protective clinical shield with negative-space medical cross & optical focus
# -------------------------------------------------------------
concept_f_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-f">
  <title id="title-f">MediLens Concept F: The Shield of Immunity</title>
  <!-- Protective Health Shield with Carved Medical Cross (true evenodd cutout) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 60 36
    L 196 36
    A 18 18 0 0 1 214 54
    L 214 116
    C 214 172, 168 214, 128 232
    C 88 214, 42 172, 42 116
    L 42 54
    A 18 18 0 0 1 60 36 Z
    M 112 72
    L 144 72
    A 8 8 0 0 1 152 80
    L 152 104
    L 176 104
    A 8 8 0 0 1 184 112
    L 184 144
    A 8 8 0 0 1 176 152
    L 152 152
    L 152 176
    A 8 8 0 0 1 144 184
    L 112 184
    A 8 8 0 0 1 104 176
    L 104 152
    L 80 152
    A 8 8 0 0 1 72 144
    L 72 112
    A 8 8 0 0 1 80 104
    L 104 104
    L 104 80
    A 8 8 0 0 1 112 72 Z
  "/>
  <!-- Central optical lens pupil inside the cross -->
  <circle cx="128" cy="128" r="12" fill="#0F172A"/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-f-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_f_svg.strip())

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

make_lockup(get_inner(concept_d_svg), "Concept D", "concept-d-lockup.svg")
make_lockup(get_inner(concept_e_pure_svg), "Concept E", "concept-e-lockup.svg")
make_lockup(get_inner(concept_f_svg), "Concept F", "concept-f-lockup.svg")

print("Concepts D, E, and F generated successfully.")

"""
Generate Round 3 Logo Concepts for MediLens:
- Concept G: The Eye of Clarity (Biomorphic / Optical Eye + Cross)
- Concept H: The Infinity Dose (Dynamic Infinity Loop: Medi + Lens)
- Concept I: The Modern M-Prism (Swiss Precision Monogram Lens)

Engineered for 100/100 svg_audit production score with single-color purity and evenodd compound paths.
"""
import os

OUT_DIR = r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\logo-options"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# Concept G: The Eye of Clarity
# Biomorphic eye formed by two curved capsule shells with central medical iris
# -------------------------------------------------------------
concept_g_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-g">
  <title id="title-g">MediLens Concept G: The Eye of Clarity</title>
  <!-- Upper & Lower Eyelid / Curved Capsule Ribbons (Compound evenodd path) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 24 128
    C 52 70, 96 46, 128 46
    C 160 46, 204 70, 232 128
    C 204 186, 160 210, 128 210
    C 96 210, 52 186, 24 128 Z
    M 48 128
    C 72 84, 104 68, 128 68
    C 152 68, 184 84, 208 128
    C 184 172, 152 188, 128 188
    C 104 188, 72 172, 48 128 Z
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
</svg>"""

# Let's refine the iris path in Concept G so it's clean and bold:
# An outer iris ring and a distinct medical plus inside
concept_g_clean_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-g">
  <title id="title-g">MediLens Concept G: The Eye of Clarity</title>
  <!-- Upper & Lower Eyelid Arcs (evenodd eye silhouette) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 20 128
    C 50 64, 96 44, 128 44
    C 160 44, 206 64, 236 128
    C 206 192, 160 212, 128 212
    C 96 212, 50 192, 20 128 Z
    M 46 128
    C 72 82, 104 66, 128 66
    C 152 66, 184 82, 210 128
    C 184 174, 152 190, 128 190
    C 104 190, 72 174, 46 128 Z
  "/>
  <!-- Iris Focus Ring (evenodd) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 84
    A 44 44 0 1 1 127.9 84 Z
    M 128 98
    A 30 30 0 1 0 128.1 98 Z
  "/>
  <!-- Central Focus Medical Cross inside Iris -->
  <path fill="#0F172A" d="
    M 118 114
    L 122 114 L 122 110
    A 6 6 0 0 1 134 110
    L 134 114 L 138 114
    A 6 6 0 0 1 144 120
    L 144 124 L 148 124
    A 6 6 0 0 1 148 132
    L 144 132 L 144 136
    A 6 6 0 0 1 138 142
    L 134 142 L 134 146
    A 6 6 0 0 1 122 146
    L 122 142 L 118 142
    A 6 6 0 0 1 112 136
    L 112 132 L 108 132
    A 6 6 0 0 1 108 124
    L 112 124 L 112 120
    A 6 6 0 0 1 118 114 Z
  "/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-g-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_g_clean_svg.strip())

# -------------------------------------------------------------
# Concept H: The Infinity Dose
# Dynamic infinity ribbon connecting Medical Cross (Medi) and Optical Lens (Lens)
# -------------------------------------------------------------
concept_h_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-h">
  <title id="title-h">MediLens Concept H: The Infinity Dose</title>
  <!-- Left Loop: Medi (Pill / Cross enclosure) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 88 64
    A 64 64 0 1 0 88 192
    C 114 192, 134 168, 150 148
    L 134 134
    C 122 150, 108 170, 88 170
    A 42 42 0 1 1 88 86
    C 108 86, 122 106, 134 122
    L 150 108
    C 134 88, 114 64, 88 64 Z
  "/>
  <!-- Right Loop: Lens (Optical focus enclosure) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 168 64
    C 142 64, 122 88, 106 108
    L 122 122
    C 134 106, 148 86, 168 86
    A 42 42 0 1 1 168 170
    C 148 170, 134 150, 122 134
    L 106 148
    C 122 168, 142 192, 168 192
    A 64 64 0 1 0 168 64 Z
  "/>
  <!-- Left Center: Medical Plus (Medi) -->
  <path fill="#0F172A" d="
    M 78 116
    L 82 116 L 82 112
    A 6 6 0 0 1 94 112
    L 94 116 L 98 116
    A 6 6 0 0 1 104 122
    L 104 126 L 108 126
    A 6 6 0 0 1 108 130
    L 104 130 L 104 134
    A 6 6 0 0 1 98 140
    L 94 140 L 94 144
    A 6 6 0 0 1 82 144
    L 82 140 L 78 140
    A 6 6 0 0 1 72 134
    L 72 130 L 68 130
    A 6 6 0 0 1 68 126
    L 72 126 L 72 122
    A 6 6 0 0 1 78 116 Z
  "/>
  <!-- Right Center: Focal Aperture (Lens) -->
  <circle cx="168" cy="128" r="16" fill="#0F172A"/>
  <!-- Inner negative hole in aperture -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 168 110
    A 18 18 0 1 1 167.9 110 Z
    M 168 120
    A 8 8 0 1 0 168.1 120 Z
  "/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-h-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_h_svg.strip())

# -------------------------------------------------------------
# Concept I: The Modern M-Prism
# Precision Swiss letterform 'M' inscribed inside an optical circle with vertex focus
# -------------------------------------------------------------
concept_i_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title-i">
  <title id="title-i">MediLens Concept I: The Modern M-Prism</title>
  <!-- Circular Optical Lens Frame (evenodd) -->
  <path fill="#0F172A" fill-rule="evenodd" d="
    M 128 20
    A 108 108 0 1 1 127.9 20 Z
    M 128 42
    A 86 86 0 1 0 128.1 42 Z
  "/>
  <!-- Inscribed Precision Monogram M -->
  <!-- Left Stem -->
  <rect x="66" y="80" width="22" height="106" rx="11" fill="#0F172A"/>
  <!-- Right Stem -->
  <rect x="168" y="80" width="22" height="106" rx="11" fill="#0F172A"/>
  <!-- Diagonal V-Prism Chevron -->
  <path fill="#0F172A" d="
    M 88 94
    L 128 148
    L 168 94
    L 168 118
    L 128 172
    L 88 118
    Z
  "/>
  <!-- Focal Aperture / Dot at Upper Vertex -->
  <circle cx="128" cy="80" r="14" fill="#0F172A"/>
</svg>"""

with open(os.path.join(OUT_DIR, "concept-i-symbol.svg"), "w", encoding="utf-8") as f:
    f.write(concept_i_svg.strip())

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

make_lockup(get_inner(concept_g_clean_svg), "Concept G", "concept-g-lockup.svg")
make_lockup(get_inner(concept_h_svg), "Concept H", "concept-h-lockup.svg")
make_lockup(get_inner(concept_i_svg), "Concept I", "concept-i-lockup.svg")

print("Concepts G, H, and I generated successfully.")

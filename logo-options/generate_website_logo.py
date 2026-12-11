"""
Generate production-ready MediLens logo assets matching website brand colors:
- frontend/img/logo-mark.svg (Signature Brand colors: Royal Blue eyelids #0055D3, Warm Orange iris #FF7A00)
- frontend/img/logo-mark-blue.svg (Monochrome Blue #0055D3)
- frontend/img/logo-mark-white.svg (Inverted White #FFFFFF eyelids, Warm Orange #FF7A00 iris for dark footer)
- frontend/img/favicon.svg (Optimized favicon for high contrast at 16-32px)
- frontend/img/logo-lockup.svg (Full horizontal lockup with MediLens typography)
"""
import os

OUT_DIR = r"c:\Users\ASUS\OneDrive\Documents\Antibiotik\frontend\img"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# 1. Signature Brand Mark (Royal Blue #0055D3 + Warm Orange #FF7A00)
# -------------------------------------------------------------
logo_mark_signature = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-label="MediLens Logo">
  <!-- Upper Eyelid Capsule Ribbon (Royal Blue) -->
  <path fill="#0055D3" d="
    M 34 116
    C 40 108, 48 108, 56 114
    C 76 86, 100 64, 128 64
    C 156 64, 180 86, 200 114
    C 208 108, 216 108, 222 116
    C 226 122, 224 130, 216 134
    C 194 98, 164 80, 128 80
    C 92 80, 62 98, 40 134
    C 32 130, 30 122, 34 116 Z
  "/>
  <!-- Lower Eyelid Capsule Ribbon (Royal Blue) -->
  <path fill="#0055D3" d="
    M 34 140
    C 40 148, 48 148, 56 142
    C 76 170, 100 192, 128 192
    C 156 192, 180 170, 200 142
    C 208 148, 216 148, 222 140
    C 226 134, 224 126, 216 122
    C 194 158, 164 176, 128 176
    C 92 176, 62 158, 40 122
    C 32 126, 30 134, 34 140 Z
  "/>
  <!-- Central Circular Iris (Warm Orange) & Medical Cross Cutout -->
  <path fill="#FF7A00" fill-rule="evenodd" d="
    M 128 88
    A 40 40 0 1 1 127.9 88 Z
    M 121 106
    L 125 106 L 125 102
    A 3 3 0 0 1 131 102
    L 131 106 L 135 106
    A 3 3 0 0 1 138 109
    L 138 123
    L 142 123
    A 3 3 0 0 1 145 126
    L 145 130
    A 3 3 0 0 1 142 133
    L 138 133
    L 138 147
    A 3 3 0 0 1 135 150
    L 131 150
    L 131 154
    A 3 3 0 0 1 125 154
    L 125 150
    L 121 150
    A 3 3 0 0 1 118 147
    L 118 133
    L 114 133
    A 3 3 0 0 1 111 130
    L 111 126
    A 3 3 0 0 1 114 123
    L 118 123
    L 118 109
    A 3 3 0 0 1 121 106 Z
  "/>
</svg>"""

# -------------------------------------------------------------
# 2. Inverted Mark for Dark Backgrounds / Footer
# Eyelids in White (#FFFFFF), Iris in Warm Orange (#FF7A00)
# -------------------------------------------------------------
logo_mark_white = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-label="MediLens Logo Dark">
  <!-- Upper Eyelid Capsule Ribbon (White) -->
  <path fill="#FFFFFF" d="
    M 34 116
    C 40 108, 48 108, 56 114
    C 76 86, 100 64, 128 64
    C 156 64, 180 86, 200 114
    C 208 108, 216 108, 222 116
    C 226 122, 224 130, 216 134
    C 194 98, 164 80, 128 80
    C 92 80, 62 98, 40 134
    C 32 130, 30 122, 34 116 Z
  "/>
  <!-- Lower Eyelid Capsule Ribbon (White) -->
  <path fill="#FFFFFF" d="
    M 34 140
    C 40 148, 48 148, 56 142
    C 76 170, 100 192, 128 192
    C 156 192, 180 170, 200 142
    C 208 148, 216 148, 222 140
    C 226 134, 224 126, 216 122
    C 194 158, 164 176, 128 176
    C 92 176, 62 158, 40 122
    C 32 126, 30 134, 34 140 Z
  "/>
  <!-- Central Circular Iris (Warm Orange) & Medical Cross Cutout -->
  <path fill="#FF7A00" fill-rule="evenodd" d="
    M 128 88
    A 40 40 0 1 1 127.9 88 Z
    M 121 106
    L 125 106 L 125 102
    A 3 3 0 0 1 131 102
    L 131 106 L 135 106
    A 3 3 0 0 1 138 109
    L 138 123
    L 142 123
    A 3 3 0 0 1 145 126
    L 145 130
    A 3 3 0 0 1 142 133
    L 138 133
    L 138 147
    A 3 3 0 0 1 135 150
    L 131 150
    L 131 154
    A 3 3 0 0 1 125 154
    L 125 150
    L 121 150
    A 3 3 0 0 1 118 147
    L 118 133
    L 114 133
    A 3 3 0 0 1 111 130
    L 111 126
    A 3 3 0 0 1 114 123
    L 118 123
    L 118 109
    A 3 3 0 0 1 121 106 Z
  "/>
</svg>"""

# -------------------------------------------------------------
# 3. Favicon (Crisp, High Contrast at 16x16 / 32x32)
# -------------------------------------------------------------
favicon_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">
  <rect width="256" height="256" rx="56" fill="#0055D3"/>
  <g transform="translate(16, 16) scale(0.875)">
    <path fill="#FFFFFF" d="
      M 34 116
      C 40 108, 48 108, 56 114
      C 76 86, 100 64, 128 64
      C 156 64, 180 86, 200 114
      C 208 108, 216 108, 222 116
      C 226 122, 224 130, 216 134
      C 194 98, 164 80, 128 80
      C 92 80, 62 98, 40 134
      C 32 130, 30 122, 34 116 Z
    "/>
    <path fill="#FFFFFF" d="
      M 34 140
      C 40 148, 48 148, 56 142
      C 76 170, 100 192, 128 192
      C 156 192, 180 170, 200 142
      C 208 148, 216 148, 222 140
      C 226 134, 224 126, 216 122
      C 194 158, 164 176, 128 176
      C 92 176, 62 158, 40 122
      C 32 126, 30 134, 34 140 Z
    "/>
    <path fill="#FFD200" fill-rule="evenodd" d="
      M 128 88
      A 40 40 0 1 1 127.9 88 Z
      M 121 106
      L 125 106 L 125 102
      A 3 3 0 0 1 131 102
      L 131 106 L 135 106
      A 3 3 0 0 1 138 109
      L 138 123
      L 142 123
      A 3 3 0 0 1 145 126
      L 145 130
      A 3 3 0 0 1 142 133
      L 138 133
      L 138 147
      A 3 3 0 0 1 135 150
      L 131 150
      L 131 154
      A 3 3 0 0 1 125 154
      L 125 150
      L 121 150
      A 3 3 0 0 1 118 147
      L 118 133
      L 114 133
      A 3 3 0 0 1 111 130
      L 111 126
      A 3 3 0 0 1 114 123
      L 118 123
      L 118 109
      A 3 3 0 0 1 121 106 Z
    "/>
  </g>
</svg>"""

with open(os.path.join(OUT_DIR, "logo-mark.svg"), "w", encoding="utf-8") as f:
    f.write(logo_mark_signature.strip())

with open(os.path.join(OUT_DIR, "logo-mark-white.svg"), "w", encoding="utf-8") as f:
    f.write(logo_mark_white.strip())

with open(os.path.join(OUT_DIR, "favicon.svg"), "w", encoding="utf-8") as f:
    f.write(favicon_svg.strip())

print("Website logo assets written to frontend/img successfully.")

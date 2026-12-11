with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

v2_start = html.find("<div x-show=\"currentRoute === 'pengertian'\"")
v3_marker = html.find("<!-- VIEW 3: ATURAN PENGGUNAAN")
v3_start = html.find("<div x-show=\"currentRoute === 'aturan'\"")
v4_marker = html.find("<!-- VIEW 4: RESISTENSI ANTIBIOTIK")
v4_start = html.find("<div x-show=\"currentRoute === 'resistensi'\"")
v5_marker = html.find("<!-- VIEW 5: BENTUK SEDIAAN")
v5_start = html.find("<div x-show=\"currentRoute === 'sediaan'\"")
v6_marker = html.find("<!-- VIEW 6: KATALOG")

print("v2_start:", v2_start, "v3_marker:", v3_marker)
print("v3_start:", v3_start, "v4_marker:", v4_marker)
print("v4_start:", v4_start, "v5_marker:", v5_marker)
print("v5_start:", v5_start, "v6_marker:", v6_marker)

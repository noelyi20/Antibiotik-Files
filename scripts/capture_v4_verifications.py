import urllib.request, json, subprocess, time, os

msedge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(msedge):
    msedge = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

art_dir = r"C:\Users\ASUS\.gemini\antigravity\brain\3ecaba22-9a38-4a19-9ccb-eca381daff40"

captures = [
    # 1. English Educational Module 1: Pengertian & Fungsi
    {
        "url": "http://127.0.0.1:8000/#/pengertian?lang=en",
        "out": os.path.join(art_dir, "bilingual-pengertian-en-1440.png"),
        "window": "1440,900"
    },
    # 2. English Educational Module 2: Aturan Penggunaan
    {
        "url": "http://127.0.0.1:8000/#/aturan?lang=en",
        "out": os.path.join(art_dir, "bilingual-aturan-en-1440.png"),
        "window": "1440,900"
    },
    # 3. English Educational Module 3: Resistensi AMR
    {
        "url": "http://127.0.0.1:8000/#/resistensi?lang=en",
        "out": os.path.join(art_dir, "bilingual-resistensi-en-1440.png"),
        "window": "1440,900"
    },
    # 4. English Educational Module 4: 6 Bentuk Sediaan
    {
        "url": "http://127.0.0.1:8000/#/sediaan?lang=en",
        "out": os.path.join(art_dir, "bilingual-sediaan-en-1440.png"),
        "window": "1440,900"
    },
    # 5. English Catalog with BPOM Box & Filters
    {
        "url": "http://127.0.0.1:8000/#/pencarian?lang=en",
        "out": os.path.join(art_dir, "bilingual-catalog-bpom-en-1440.png"),
        "window": "1440,900"
    },
    # 6. English Profile Portal
    {
        "url": "http://127.0.0.1:8000/#/profil?lang=en",
        "out": os.path.join(art_dir, "bilingual-profile-portal-en-1440.png"),
        "window": "1440,900"
    },
    # 7. Cloudflare Mobile 390px View - English Educational Module 1
    {
        "url": "https://detect-vehicle-orientation-description.trycloudflare.com/#/pengertian?lang=en",
        "out": os.path.join(art_dir, "bilingual-cf-mobile-pengertian-390.png"),
        "window": "390,844"
    },
    # 8. Cloudflare Mobile 390px View - English 6 Dosage Forms
    {
        "url": "https://detect-vehicle-orientation-description.trycloudflare.com/#/sediaan?lang=en",
        "out": os.path.join(art_dir, "bilingual-cf-mobile-sediaan-390.png"),
        "window": "390,844"
    }
]

for cap in captures:
    cmd = [
        msedge,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={cap['window']}",
        f"--screenshot={cap['out']}",
        cap["url"]
    ]
    print(f"Capturing: {os.path.basename(cap['out'])} from {cap['url']}...")
    try:
        proc = subprocess.run(cmd, timeout=20, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(1)
        if os.path.exists(cap["out"]):
            print(f"  OK: {os.path.basename(cap['out'])} ({os.path.getsize(cap['out'])} bytes)")
        else:
            print(f"  FAILED to save {cap['out']}")
    except Exception as e:
        print(f"  ERROR: {e}")

print("All captures completed.")

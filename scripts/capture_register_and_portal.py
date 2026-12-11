import subprocess, time, os

msedge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(msedge):
    msedge = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

art_dir = r"C:\Users\ASUS\.gemini\antigravity\brain\3ecaba22-9a38-4a19-9ccb-eca381daff40"

captures = [
    {
        "url": "http://127.0.0.1:8000/#/profil?lang=en",
        "out": os.path.join(art_dir, "bilingual-profile-portal-en-1440.png"),
        "window": "1440,900"
    },
    {
        "url": "http://127.0.0.1:8000/#/profil?tab=register&lang=en",
        "out": os.path.join(art_dir, "bilingual-profile-register-en-1440.png"),
        "window": "1440,1100"
    },
    {
        "url": "https://detect-vehicle-orientation-description.trycloudflare.com/#/beranda?lang=en",
        "out": os.path.join(art_dir, "bilingual-cf-mobile-home-en-390.png"),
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
    except Exception as e:
        print(f"  ERROR: {e}")

print("All captures completed.")

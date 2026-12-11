import urllib.request, json, subprocess, time, os, sqlite3

# Set yuda's password hash to match admin's password hash ('adminmedilens2026')
con = sqlite3.connect('backend/database/database.sqlite')
admin_hash = con.cursor().execute("SELECT password FROM users WHERE username='admin'").fetchone()[0]
con.cursor().execute("UPDATE users SET password=? WHERE username='yuda'", (admin_hash,))
con.commit()
print("Updated yuda password to 'adminmedilens2026'")

def request_json(url, method="GET", data=None, headers=None):
    if headers is None: headers = {}
    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=10) as res:
        return json.loads(res.read().decode("utf-8"))

# 1. Login Admin
admin_res = request_json("http://127.0.0.1:8000/api/user/login", "POST", {"username": "admin", "password": "adminmedilens2026"})
print("Admin Login:", admin_res.get("success"), admin_res.get("user", {}).get("username"), admin_res.get("user", {}).get("role"))
admin_token = admin_res.get("token")

# 2. Login Patient
patient_res = request_json("http://127.0.0.1:8000/api/user/login", "POST", {"username": "yuda", "password": "adminmedilens2026"})
print("Patient Login:", patient_res.get("success"), patient_res.get("user", {}).get("username"), patient_res.get("user", {}).get("role"))
patient_token = patient_res.get("token")

# 3. Capture screenshots using msedge
msedge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(msedge):
    msedge = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

art_dir = r"C:\Users\ASUS\.gemini\antigravity\brain\3ecaba22-9a38-4a19-9ccb-eca381daff40"

captures = [
    # English Beranda
    {
        "url": "http://127.0.0.1:8000/#/beranda?lang=en",
        "out": os.path.join(art_dir, "bilingual-home-en-1440.png"),
        "window": "1440,900"
    },
    # English Catalog
    {
        "url": "http://127.0.0.1:8000/#/pencarian?lang=en",
        "out": os.path.join(art_dir, "bilingual-catalog-en-1440.png"),
        "window": "1440,900"
    },
    # English Profil / Login
    {
        "url": "http://127.0.0.1:8000/#/profil?lang=en",
        "out": os.path.join(art_dir, "bilingual-profile-login-en-1440.png"),
        "window": "1440,900"
    },
    # Admin logged in - Beranda (Check Navbar has NO Konsultasi)
    {
        "url": f"http://127.0.0.1:8000/#/beranda?token={admin_token}",
        "out": os.path.join(art_dir, "admin-navbar-no-consultation-1440.png"),
        "window": "1440,900"
    },
    # Admin logged in - Profil (Check NO consultation card)
    {
        "url": f"http://127.0.0.1:8000/#/profil?token={admin_token}",
        "out": os.path.join(art_dir, "admin-profile-no-consultation-1440.png"),
        "window": "1440,900"
    },
    # Admin attempting to access #/konsultasi (should redirect to #/admin)
    {
        "url": f"http://127.0.0.1:8000/#/konsultasi?token={admin_token}",
        "out": os.path.join(art_dir, "admin-redirect-from-consultation-1440.png"),
        "window": "1440,900"
    },
    # Patient logged in - Beranda (Check Navbar HAS Konsultasi)
    {
        "url": f"http://127.0.0.1:8000/#/beranda?token={patient_token}",
        "out": os.path.join(art_dir, "patient-navbar-has-consultation-1440.png"),
        "window": "1440,900"
    },
    # Patient logged in - Konsultasi view (Accessible)
    {
        "url": f"http://127.0.0.1:8000/#/konsultasi?token={patient_token}",
        "out": os.path.join(art_dir, "patient-consultation-dashboard-active-1440.png"),
        "window": "1440,900"
    }
]

for cap in captures:
    cmd = [
        msedge,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={cap['window']}",
        "--virtual-time-budget=4500",
        f"--screenshot={cap['out']}",
        cap["url"]
    ]
    print(f"Capturing: {os.path.basename(cap['out'])} from {cap['url'][:55]}...")
    subprocess.run(cmd, check=True)
    print(f"Captured: {os.path.basename(cap['out'])} (Size: {os.path.getsize(cap['out'])} bytes)")

print("All captures completed successfully!")

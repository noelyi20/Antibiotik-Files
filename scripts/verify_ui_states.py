import urllib.request, json, subprocess, time, os

def test_api():
    req = urllib.request.Request("http://127.0.0.1:8000/api/home")
    with urllib.request.urlopen(req, timeout=5) as res:
        data = json.loads(res.read().decode('utf-8'))
        print("API Home Status:", res.status, "Medicines count:", len(data.get("popular_medicines", [])))

def login_user(username, password):
    url = "http://127.0.0.1:8000/api/auth/login"
    payload = json.dumps({"username": username, "password": password}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=5) as res:
        data = json.loads(res.read().decode("utf-8"))
        return data

test_api()
admin_data = login_user("admin", "adminmedilens2026")
print("Admin login success:", admin_data.get("success"), "Role:", admin_data.get("user", {}).get("role"))
admin_token = admin_data.get("token")

patient_data = login_user("yuda", "yuda12345")
print("Patient login success:", patient_data.get("success"), "Role:", patient_data.get("user", {}).get("role"))
patient_token = patient_data.get("token")

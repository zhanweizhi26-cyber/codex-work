import subprocess
result = subprocess.run(["powershell", "-c", "Get-ItemProperty 'HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Fonts' | Select-Object *"], capture_output=True, text=True, timeout=10)
lines = result.stdout.split(chr(10))
for l in lines:
    low = l.lower()
    if "yahei" in low or "msyh" in low or "simsun" in low or "simhei" in low or "noto" in low or "wenquan" in low or "source han" in low:
        print(l.strip())
print("---")
print("Total lines:", len(lines))

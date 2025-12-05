import warnings
import sys
import os
from contextlib import redirect_stderr
from io import StringIO

# Suppress all warnings before importing anything
warnings.filterwarnings('ignore')
os.environ["PYTHONWARNINGS"] = "ignore"

# Temporarily redirect stderr during urllib3 import to suppress the warning
_stderr = sys.stderr
try:
    sys.stderr = StringIO()
    import requests
    import urllib3
finally:
    sys.stderr = _stderr

# Disable all SSL and urllib3 warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
urllib3.disable_warnings(urllib3.exceptions.NotOpenSSLWarning)

# 1. อ่าน URLs จาก hosts.txt
def read_hosts(filename="hosts.txt"):
    """Read URLs from hosts.txt file, one per line"""
    hosts = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    # Remove any trailing quotes or whitespace
                    line = line.strip('"\'')
                    if line:
                        hosts.append(line)
    except FileNotFoundError:
        print(f"Error: {filename} not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading {filename}: {e}")
        sys.exit(1)
    return hosts

# 2. กำหนด Headers ให้ตรงกับ Request
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.113 Safari/537.36 Assetnote/1.0.0",
    "Next-Action": "x",
    "X-Nextjs-Request-Id": "b5dce965",
    "Next-Router-State-Tree": '%5B%22%22%2C%7B%22children%22%3A%5B%22__PAGE__%22%2C%7B%7D%2Cnull%2Cnull%5D%7D%2Cnull%2Cnull%2Ctrue%5D',
}

# 3. เตรียมข้อมูล Multipart
# name="1" -> {}
# name="0" -> ["$1:a:a"]
files = {
    '1': (None, '{}'),
    '0': (None, '["$1:a:a"]')
}

# อ่าน URLs จาก hosts.txt
target_urls = read_hosts()

if not target_urls:
    print("No URLs found in hosts.txt")
    sys.exit(1)

# ทดสอบแต่ละ URL
for target_url in target_urls:
    print(f"\n{'='*60}")
    print(f"Testing: {target_url}")
    print(f"{'='*60}")
    
    try:
        # ส่ง Request (verify=False เพื่อข้าม SSL certificate verification)
        response = requests.post(target_url, headers=headers, files=files, verify=False)

        print(f"Status Code: {response.status_code}")
        print("Response Headers:")
        print(response.headers)
        print("\nResponse Body Preview:")
        print(response.text[:500])

    except Exception as e:
        print(f"Error: {e}")
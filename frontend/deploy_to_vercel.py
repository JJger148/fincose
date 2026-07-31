#!/usr/bin/env python3
import json
import base64
import urllib.request
import urllib.error

TOKEN = "vck_6uFCrQ2LNvCdIKyJi6RoXXruccX2md48RVMg4snxZdwpUF3yXx263Cau"

# Read zip content
with open('deploy.zip', 'rb') as f:
    zip_content = base64.b64encode(f.read()).decode()

# Create deployment payload - try without project creation
payload = {
    "name": "fincose",
    "files": [
        {
            "file": "dist.zip",
            "data": zip_content,
            "encoding": "base64"
        }
    ],
    "target": "production"
}

print(f"Payload created, zip content: {len(zip_content)} bytes")

# Make API call
data = json.dumps(payload).encode('utf-8')
req = urllib.request.Request(
    'https://api.vercel.com/v13/deployments',
    data=data,
    headers={
        'Authorization': f'Bearer {TOKEN}',
        'Content-Type': 'application/json'
    },
    method='POST'
)

try:
    with urllib.request.urlopen(req) as response:
        result = response.read().decode()
        print("Success!")
        print(result)
except urllib.error.HTTPError as e:
    print(f"Error: {e.code}")
    print(e.read().decode())

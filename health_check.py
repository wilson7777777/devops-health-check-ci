import requests
import sys

TARGET_URL = "https://www.google.com" 

try:
    print(f"Attempting to connect to {TARGET_URL}...")
    response = requests.get(TARGET_URL, timeout=10)
    
    if response.status_code == 200:
        print(f"✅ Success! Status Code: {response.status_code}")
        sys.exit(0) 
    else:
        print(f"❌ Failure. Status Code: {response.status_code}")
        sys.exit(1)
        
except requests.exceptions.RequestException as e:
    print(f"🚨 Connection Error/Timeout: {e}")
    sys.exit(1)

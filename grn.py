import requests
import uuid
import json

def generate_tokens(count):
    tokens = []
    url = "https://freefire-api-gateway.garena.com/v1/guest_register"
    
    # Naya Headers jo security bypass karega
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Dalvik/2.1.0 (Linux; U; Android 12; Pixel 6 Build/SD1A.210817.036)",
        "Connection": "Keep-Alive"
    }
    
    for i in range(count):
        device_id = str(uuid.uuid4()).replace("-", "")[:16]
        payload = {"device_id": device_id, "region": "IND"}
        try:
            # 10 second ka wait time diya hai
            r = requests.post(url, json=payload, headers=headers, timeout=10)
            if r.status_code == 200:
                tkn = r.json().get("access_token")
                tokens.append(tkn)
                print(f"✅ Generated Token {i+1}")
            else:
                print(f"❌ Server Reject: {r.status_code}")
        except Exception as e:
            print(f"⚠️ Network Error: Try Flight Mode")
    
    with open('tokens.json', 'w') as f:
        json.dump(tokens, f)
    print("\n🔥 tokens.json ready hai!")

generate_tokens(5) # Testing ke liye sirf 5


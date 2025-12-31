import requests
import sys

def check_server():
    base_url = "http://127.0.0.1:5000"
    print(f"Testing connectivity to {base_url}...")
    
    # 1. Check Root (HTML)
    try:
        resp = requests.get(base_url, timeout=2)
        if resp.status_code == 200 and "<html" in resp.text.lower():
            print("[OK] Frontend (HTML) is accessible.")
        else:
            print(f"[ERROR] Frontend Issue: Status {resp.status_code}")
    except Exception as e:
        print(f"[ERROR] Could not connect to frontend: {e}")
        return

    # 2. Check API (Weather integration)
    try:
        api_url = f"{base_url}/recommend/meal"
        params = {"user_id": 1, "time": "午餐", "city": "Beijing"}
        resp = requests.get(api_url, params=params, timeout=5)
        
        if resp.status_code == 200:
            data = resp.json()
            meta = data.get('meta', {})
            weather = meta.get('weather')
            fallback = meta.get('fallback_weather_used')
            
            print(f"[OK] API Response: 200 OK")
            print(f"   Weather detected: {weather}")
            
            if fallback:
                 print("   [WARN] Warning: Using fallback weather (API Key might not be working in Flask yet)")
            else:
                 print("   [SUCCESS] Success: Live weather data is being used!")
        else:
            print(f"[ERROR] API Error: {resp.status_code}")
            
    except Exception as e:
        print(f"[ERROR] API Connection Failed: {e}")

if __name__ == "__main__":
    check_server()

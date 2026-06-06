import requests
import hashlib


HIBP_API_URL = "https://api.pwnedpasswords.com/range/"
REQUEST_TIMEOUT = 5


def check_breach(password):
    
    if not password:
        return False

    hash = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = hash[:5]
    suffix = hash[5:]

    try:
        response = requests.get(f"{HIBP_API_URL}{prefix}", timeout=REQUEST_TIMEOUT)
    except requests.Timeout:
        return {"error": "Request timed out - please try again"}
    except requests.RequestException as e:
        return {"error": str(e)}
            
    if response.status_code != 200:
        return False

    for line in response.text.splitlines():
        candidate, count = line.split(":")
        if candidate == suffix:
            return {"pswd": candidate, "count": count}

    return False

if __name__ == "__main__":
    password = input("Enter password: ").strip()
    result = check_breach(password)
    print("Breached") if result else print("Safe")

import requests
from datetime import datetime

def get_aqi(city):
    api_key = "effae881649ee27e4303717ec929181a982b6fed"    # keep your actual token
    url = f"https://api.waqi.info/feed/{city}/?token={api_key}"
    
    response = requests.get(url)
    data = response.json()
    
    if data["status"] == "ok":
        aqi = data["data"]["aqi"]
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        print("\n" + "="*40)
        print("   AIR QUALITY INDEX ANALYZER")
        print("="*40)
        print(f"  City     : {city.capitalize()}")
        print(f"  AQI      : {aqi}")
        print(f"  Checked  : {time_now}")
        print("-"*40)
        
        if aqi <= 50:
            print("  Status   : GOOD ✓")
            print("  Advice   : Safe to go outside")
        elif aqi <= 100:
            print("  Status   : MODERATE ⚠")
            print("  Advice   : Sensitive groups be cautious")
        elif aqi <= 150:
            print("  Status   : UNHEALTHY for sensitive groups")
            print("  Advice   : Reduce outdoor activity")
        elif aqi <= 200:
            print("  Status   : UNHEALTHY ✗")
            print("  Advice   : Limit outdoor activity")
        else:
            print("  Status   : VERY UNHEALTHY ✗✗")
            print("  Advice   : Stay indoors")
        
        print("="*40)
    else:
        print("City not found. Try another name.")

city = input("Enter city name: ")
get_aqi(city)

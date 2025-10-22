import requests
import csv
import time
from datetime import datetime
import os

# 🔹 إعدادات عامة
DATA_FILE = r"C:\Users\s4410\Documents\SmartCaptain\backend\data.csv"
SERVER_URL = "http://127.0.0.1:8080/api/data"
DEVICE_ID = "SUB_SIM_001"

# 🧾 تحميل البيانات من ملف CSV
def load_data():
    data_list = []
    if not os.path.exists(DATA_FILE):
        print(f"❌ File not found: {DATA_FILE}")
        return data_list

    with open(DATA_FILE, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data_list.append({
                "temperature": float(row["temperature"]),
                "salinity": float(row["salinity"]),
                "turbidity": float(row["turbidity"]),
                "dissolved_oxygen": float(row["dissolved_oxygen"]),
            })
    return data_list


# 📤 إرسال البيانات إلى السيرفر
def send_data(data):
    data["device_id"] = DEVICE_ID
    try:
        response = requests.post(SERVER_URL, json=data)
        timestamp = datetime.now().strftime("%H:%M:%S")

        if response.status_code == 200:
            print(f"\n[{timestamp}] ✅ Data Sent Successfully:")
            print(f"   🌡 Temperature: {data['temperature']} °C")
            print(f"   🌊 Salinity: {data['salinity']} PSU")
            print(f"   💧 Turbidity: {data['turbidity']} NTU")
            print(f"   🫧 Dissolved Oxygen: {data['dissolved_oxygen']} mg/L")
            print(f"   🆔 Device ID: {DEVICE_ID}")
            print("-" * 60)
        else:
            print(f"[{timestamp}] ⚠ Server Error: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print(f"❌ Connection failed! Is the server running?")  # noqa: F541


# 🚀 البرنامج الرئيسي (المحاكاة)
if __name__ == "__main__":
    print("\n🌊 Submarine Controller Simulation Started")
    data_list = load_data()

    if not data_list:
        print("⚠ No data found in data.csv. Please check the file content.")
        exit()

    print(f"📂 Loaded {len(data_list)} readings from data.csv\n")
    print("=" * 60)

    while True:
        for data in data_list:
            send_data(data)
            time.sleep(5)
            
            
    ### cd "C:\Users\s4410\Documents\SmartCaptain\controller"
    ##  python controller_sim.py 
    
        #      python "C:\Users\s4410\Documents\SmartCaptain\controller\controller_sim.py"



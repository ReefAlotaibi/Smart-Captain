from flask import Flask, request, jsonify
import csv
import os

app = Flask(__name__)

# 🔹 اسم ملف البيانات
DATA_FILE = "data.csv"

# 🔹 التأكد من وجود ملف CSV مع رؤوس الأعمدة
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["temperature", "salinity", "turbidity", "dissolved_oxygen", "device_id"])


# 📩 استقبال البيانات من الكنترول
@app.route("/api/data", methods=["POST"])
def receive_data():
    data = request.get_json()

    # حفظ البيانات في ملف CSV
    with open(DATA_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            data.get("temperature"),
            data.get("salinity"),
            data.get("turbidity"),
            data.get("dissolved_oxygen"),
            data.get("device_id")
        ])

    print(f"✅ Received data: {data}")
    return jsonify({"status": "success"}), 200


# 🚀 تشغيل السيرفر
if __name__ == "__main__":
    print("✅ Flask backend running with CSV data file")
    app.run(host="0.0.0.0", port=8080)
    
    ######      python "C:\Users\s4410\Documents\SmartCaptain\backend\app.py"
import requests
import random
import time

url = "http://127.0.0.1:8000/api/v1/shipment"

cities = ["Jakarta", "Surabaya", "Bandung", "Medan", "Semarang", "Makassar", "Yogyakarta", "Palembang"]
couriers = [("C-01", "Budi"), ("C-02", "Siti"), ("C-03", "Andi"), ("C-04", "Dewi"), ("C-05", "Rian")]
statuses = ["IN_TRANSIT", "DELIVERED", "PICKED_UP", "FAILED"]

print("Launching high-volume bulk data ingestion stream (1,000 events) to Tracksy API...")

start_time = time.time()

for i in range(1000):  
    courier_id, courier_name = random.choice(couriers)
    payload = {
        "shipment_id": f"TRX-{random.randint(10000, 99999)}",
        "courier_id": courier_id,
        "courier_name": courier_name,
        "status": random.choice(statuses),
        "latitude": random.uniform(-10.0, 5.0),
        "longitude": random.uniform(95.0, 140.0),
        "destination_city": random.choice(cities)
    }
    
    try:
        response = requests.post(url, json=payload)
        if (i + 1) % 50 == 0 or (i + 1) == 1000:
            print(f"[{i+1}/1000] Progress: Ingested successfully - HTTP Status: {response.status_code}")
    except Exception as e:
        print(f"Ingestion Error at row {i+1}: {e}")
        
    time.sleep(0.005)  # Jeda dipercepat agar 1000 data cepat selesai terkirim

end_time = time.time()
print(f"1,000 Data events ingested successfully in {round(end_time - start_time, 2)} seconds!")
print("Please refresh your Metabase dashboard now.")
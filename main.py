from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
import psycopg2

app = FastAPI(
    title="Tracksy Logistics Data Ingestion API",
    description="API for simulating and ingesting real-time logistics shipment data directly into the Data Warehouse"
)

# Configure PostgreSQL Direct Connection
db_config = {
    "host": "127.0.0.1",  # Connect directly via Docker Network
    "port": "5432",
    "database": "tracksy_warehouse",
    "user": "tracksy_user",
    "password": "tracksy_password"
}

def init_db():
    try:
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS staging_shipments (
                shipment_id VARCHAR(50),
                courier_id VARCHAR(50),
                courier_name VARCHAR(100),
                status VARCHAR(50),
                latitude TEXT,
                longitude TEXT,
                destination_city VARCHAR(100),
                timestamp TIMESTAMP
            );
        """)
        conn.commit()
        cursor.close()
        conn.close()
        print("Database initialized successfully.")
    except Exception as e:
        print(f"Database initialization failed: {e}")

# Initialize table on startup
init_db()

class ShipmentEvent(BaseModel):
    shipment_id: str
    courier_id: str
    courier_name: str
    status: str
    latitude: float
    longitude: float
    destination_city: str

@app.get("/")
def home():
    return {"status": "Tracksy Direct-Ingestion API is running successfully!"}

@app.post("/api/v1/shipment")
def ingest_shipment_data(event: ShipmentEvent):
    try:
        conn = psycopg2.connect(**db_config)
        cursor = conn.cursor()
        
        current_time = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
        
        insert_query = """
        INSERT INTO staging_shipments (shipment_id, courier_id, courier_name, status, latitude, longitude, destination_city, timestamp)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
        """
        
        cursor.execute(insert_query, (
            event.shipment_id,
            event.courier_id,
            event.courier_name,
            event.status,
            str(event.latitude),
            str(event.longitude),
            event.destination_city,
            current_time
        ))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return {
            "success": True, 
            "message": "Logistics data successfully ingested directly into PostgreSQL Data Warehouse!",
            "status_code": 200
        }
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Database ingestion failed: {str(e)}"
        )
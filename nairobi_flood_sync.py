import requests 
import psycopg 
from io import StringIO 

DB_CONFIG = "host=localhost dbname=company user=postgres password=shinobu"
NASA_API_KEY = "NASA_API_KEY"  # Replace with your actual NASA API key
# NAIROBI_BOX = "36.6,-1.5,37.1,-1.1"
LAT = -1.286389
LON = 36.817223
URL =f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/{NASA_API_KEY}/VIIRS_SNPP_NRT/world/1"
# url = url = f"https://power.larc.nasa.gov/api/temporal/daily/point?parameters=PRECTOTCORR&community=AG&latitude={LAT}&longitude={LON}&start=20260301&end=20260309&format=CSV"
# 
def sync_data():
    try:
        print("Fetching data from NASA FIRMS...")
        response = requests.get(URL)
        response.raise_for_status()
        csv_data = response.text
        print(csv_data)
        with psycopg.connect(DB_CONFIG) as conn:
            with conn.cursor() as cur:
                print("Syncing to database...")
                cur.execute("TRUNCATE TABLE nasa_lance.nasa_lance_staging;")

                with cur.copy("COPY nasa_lance.nasa_lance_staging FROM STDIN WITH (FORMAT CSV, HEADER)") as copy:
                    copy.write(csv_data)
        print("Data sync complete.")
                
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
if __name__ == "__main__":
    sync_data()

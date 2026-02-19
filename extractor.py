import os
import requests
import csv
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Configuration from .env ---
sie_token = os.getenv("sie-token")
cookie_value = os.getenv("cookie")

# --- API Details ---
API_URL = "https://mariaalvarado.sieweb.com.pe/lms/api/muro/getlistCumpleanosMuro"
HEADERS = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "es",
    "content-type": "application/json",
    "priority": "u=1, i",
    "sec-ch-ua": "\"Not(A:Brand\";v=\"8\", \"Chromium\";v=\"144\", \"Google Chrome\";v=\"144\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sie-token": sie_token,
    "x-requested-with": "XMLHttpRequest",
    "cookie": cookie_value,
    "Referer": "https://mariaalvarado.sieweb.com.pe/sistema/intranet/panel"
}

# --- Data storage ---
all_extracted_data = []
CSV_HEADERS = ["DIAMES", "USUNOM", "FECNAC"]

def fetch_data_for_month(month: int):
    """
    Fetches birthday data for a given month from the API.
    """
    if not sie_token or not cookie_value:
        print("Error: 'sie-token' or 'cookie' not found in .env. Please ensure your .env file is correctly configured.")
        return []

    print(f"Fetching data for month: {month}...")
    payload = {"mes": month}
    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload)
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for month {month}: {e}")
        return []

def extract_and_store_data(json_data: list):
    """
    Extracts DIAMES, USUNOM, FECNAC from JSON data and stores it.
    """
    for item in json_data:
        diames = item.get("DIAMES", "")
        usunom = item.get("USUNOM", "")
        fecnac = item.get("FECNAC", "")
        all_extracted_data.append({"DIAMES": diames, "USUNOM": usunom, "FECNAC": fecnac})

def write_to_csv(filename="cumpleanos_data.csv"):
    """
    Writes the extracted data to a CSV file.
    """
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=CSV_HEADERS)
            writer.writeheader()
            writer.writerows(all_extracted_data)
        print(f"\nSuccessfully wrote {len(all_extracted_data)} entries to {filename}")
    except IOError as e:
        print(f"Error writing to CSV file {filename}: {e}")

def main():
    if not sie_token or not cookie_value:
        print("Please provide 'sie-token' and 'cookie' values in your .env file.")
        print("Example .env:")
        print('sie-token="YOUR_SIE_TOKEN_HERE"')
        print('cookie="YOUR_COOKIE_VALUE_HERE"')
        return

    for month in range(1, 13): # Loop from month 1 to 12
        json_response = fetch_data_for_month(month)
        if json_response:
            extract_and_store_data(json_response)
        else:
            print(f"No data or error for month {month}. Skipping...")

    write_to_csv()

if __name__ == "__main__":
    main()

# To run this script:
# 1. Make sure you have Python installed.
# 2. Install required libraries: pip install python-dotenv requests
# 3. Create a .env file in the same directory as this script with your sie-token and cookie values:
#    sie-token="eyJhbGciOiJIUzI1NiI..."
#    cookie="PHPSESSID=aldkdg2sosfm0dgskae44ksrn3"
# 4. Run the script: python extractor.py
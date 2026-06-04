import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()

print("Scheme Name:", data["meta"]["scheme_name"])

nav_data = pd.DataFrame(data["data"])

print(nav_data.head())

nav_data.to_csv("data/raw/live_nav_125497.csv", index=False)

print("Live NAV data saved successfully!")
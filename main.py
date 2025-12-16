import requests
import json
import time
from winotify import Notification, audio 

def get_covid_data():
    r = requests.get("https://covid-api.com/api/reports/total", timeout=10)
    r.raise_for_status()
    summary_data = r.json()['data']
    cases = summary_data['confirmed']
    deaths = summary_data['deaths']
    recovered = summary_data['recovered']
    return f"Confirmed : {cases:,}\nDeaths : {deaths:,}\nRecovered : {recovered:,}"

def update():
    text = get_covid_data()
    toast = Notification(
        app_id="COVID-19 Tracker",
        title="COVID-19 Updates (Global)",
        msg=text,
        duration="long" 
    )
    toast.show() 
    time.sleep(60)

while True:
    try:
        update()
    except Exception as e:
        print(f"An error occurred: {e}")
        time.sleep(300) 
import requests,time
from fastapi import HTTPException


url = "http://127.0.0.1:8000/health"
check_counter = 0
app_state = "unknown"
prev_state ="unknown"

while True:
    try:
        responce = requests.get(url,timeout=5)
        if(responce.status_code==200):
            app_state= "healthy"
            check_counter = 0
        elif(responce.status_code == 500):
            check_counter+=1
            # print(responce.status_code)
        else:
            check_counter+=1

    except requests.exceptions.ConnectionError:
        check_counter+=1
    except requests.exceptions.Timeout:
        check_counter += 1
        print("Request timed out")
    if (check_counter >= 3):
        app_state= "unhealthy"
    if(prev_state != app_state):
        prev_state = app_state
        print(app_state)
    time.sleep(5)



import requests
import time


retries = 3
for ettempt in range(retries):
    try:
        # Simulate an API call that may fail
        response = requests.get("https://jsonplaceholder.typicode.com/posts")
        response.raise_for_status()  # Raise an error for bad responses
        print("API call successful!")
        break  # Exit the loop if the call was successful

    except Exception as e:
        print(f"Attempt {ettempt + 1} failed: {e}")
        time.sleep(2)  # Wait for 2 seconds before retrying

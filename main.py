import requests
import webbrowser
import json 
import time

freepik_api = "your_free_pik_api"

def image(prompt):
    url = "https://api.freepik.com/v1/ai/mystic"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "x-freepik-api-key": freepik_api
    }
    payload = {
    "prompt": prompt,
    "aspect_ratio": "widescreen_16_9"
    }

    response = requests.post(url, json=payload, headers=headers)
    return response.json()

# import requests
def get_image_status(task_id):
    url = f"https://api.freepik.com/v1/ai/mystic/{task_id}"

    headers = {"x-freepik-api-key": freepik_api}

    response = requests.get(url, headers=headers)

    return response.json()


image_prompt = input("Enter a prompt for the image: ")
response = image(image_prompt)

tassk_id = response['data']['task_id']

# tassk_id is used for fetching your image from freepik using json from response 
# print(response), 
image_link = get_image_status(tassk_id)
link = image_link['data']['generated'][0]
webbrowser.open(link)


import requests
import base64

# Read image and encode to base64
with open("your_image.jpg", "rb") as img_file:
    image_b64 = base64.b64encode(img_file.read()).decode("utf-8")

payload = {
    "image_base64": image_b64
}

response = requests.post("http://127.0.0.1:5000/validate", json=payload)
print(response.json())
import os
from dotenv import load_dotenv
import google.generativeai as genai
import tkinter as tk
from tkinter import filedialog
from PIL import Image

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

def validate_image_with_gemini(image_path: str, brand_name: str):
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    with open(image_path, "rb") as img_file:
        image_bytes = img_file.read()
    prompt = f"Analyze the texture of this image and determine if it matches the TMT Bar brand: {brand_name}. Respond with a match or not and reasoning."
    response = model.generate_content([
        prompt,
        {"mime_type": "image/jpeg", "data": image_bytes}
    ])
    return response.text

def upload_image_and_validate():
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(
        title="Select an image of TMT Bar",
        filetypes=[("Image files", "*.jpg;*.jpeg;*.png")]
    )
    if not file_path:
        print("No image selected.")
        return
    brand_names = ["Jindal", "Panther", "5500"]  # Add your brand names here
    for brand_name in brand_names:
        print(f"Checking match for brand: {brand_name}")
        result = validate_image_with_gemini(file_path, brand_name)
        print("Gemini LLM result:")
        print(result)
        if "match" in result.lower() and "not" not in result.lower():
            print(f"Match found for brand: {brand_name}. Stopping search.")
            break

if __name__ == "__main__":
    upload_image_and_validate()

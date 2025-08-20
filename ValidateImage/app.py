import os
import base64
from flask import Flask, request, jsonify
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

app = Flask(__name__)

BRAND_NAMES = ["Jindal", "Panther", "5500"]  # Add your brand names here


def validate_image_with_gemini(image_bytes: bytes, brand_name: str):
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    prompt = f"Analyze the texture of this image and determine if it matches the TMT Bar brand: {brand_name}. Respond with a match or not and reasoning."
    response = model.generate_content([
        prompt,
        {"mime_type": "image/jpeg", "data": image_bytes}
    ])
    return response.text

@app.route('/validate', methods=['POST'])
def validate():
    data = request.get_json()
    image_b64 = data.get('image_base64')
    if not image_b64:
        return jsonify({"error": "No image_base64 provided"}), 400
    try:
        image_bytes = base64.b64decode(image_b64)
    except Exception:
        return jsonify({"error": "Invalid base64 image"}), 400
    for brand_name in BRAND_NAMES:
        result = validate_image_with_gemini(image_bytes, brand_name)
        if "match" in result.lower() and "not" not in result.lower():
            return jsonify({"match": True, "brand": brand_name, "result": result})
    return jsonify({"match": False, "result": "No brand matched."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

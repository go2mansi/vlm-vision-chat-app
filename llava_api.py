
import requests
import base64
import io

API_URL = "https://api-inference.huggingface.co/models/llava-hf/llava-1.5-7b-hf"
# HEADERS = {"Authorization": "Bearer YOUR_TOKEN_HERE"}

def query_llava(image, prompt):
    # Resize + compress
    image = image.resize((384, 384))
    buffered = io.BytesIO()
    image.save(buffered, format="JPEG", quality=40)

    img_str = base64.b64encode(buffered.getvalue()).decode()

    payload = {
        "inputs": {
            "image": img_str,
            "prompt": prompt
        }
    }

    response = requests.post(API_URL, headers=HEADERS, json=payload)

    # 🔥 Handle non-JSON safely
    try:
        return response.json()
    except:
        return {
            "error": "Non-JSON response",
            "status_code": response.status_code,
            "text": response.text[:300]
        }
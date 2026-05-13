🚀 Vision-Language Chat AI (BLIP + LLaVA)

A ChatGPT-style multimodal AI assistant that understands images and answers natural language questions in real time.

✨ Overview

Vision-Language Chat AI is an interactive application that combines computer vision + natural language processing to enable seamless conversations about images.

Upload an image and chat with it — just like ChatGPT, but with vision.

🎯 Key Features

💬 ChatGPT-style UI (interactive conversation)

🖼️ Image Understanding

🧠 Caption Generation (BLIP)

❓ Visual Question Answering

🤖 Advanced Reasoning (LLaVA API)

🔁 Conversation Memory

⚡ Real-time Responses

🧠 Models & Tech
BLIP (Bootstrapping Language-Image Pretraining) – by Salesforce
LLaVA (Vision + LLM reasoning)
Powered by Hugging Face Transformers

🛠️ Tech Stack
Python
PyTorch
Streamlit
HuggingFace Transformers
REST APIs

📸 Demo
<img width="571" height="212" alt="Screenshot 1" src="https://github.com/user-attachments/assets/7e095a99-d578-43ea-a11d-b68d4896fbe9" />

<img width="581" height="215" alt="Screenshot 2" src="https://github.com/user-attachments/assets/9627976e-48e2-48c5-b737-cf279a1ac940" />

🚀 How It Works
User uploads an image
Image is processed via BLIP model
User asks questions in chat format

System:
Uses BLIP for caption + QA
Uses LLaVA API for advanced reasoning
Response displayed in chat UI


⚙️ Installation
git clone https://github.com/yourusername/vlm-vision-chat-app.git
cd vlm-vision-chat-app
pip install -r requirements.txt

▶️ Run the App
streamlit run app.py

💡 Example Queries

“What is happening in this image?”

“Describe this scene in detail”

“What objects are visible?”

“Is this indoor or outdoor?”

🧪 Challenges & Learnings

Handling large model inference locally

Managing API constraints (payload limits, latency)

Improving output using prompt engineering + decoding strategies

Building a stateful chat interface in Streamlit

🚧 Future Roadmap

🔥 Edge AI deployment (NVIDIA Jetson)
🎥 Real-time webcam support
🧠 Fine-tuned multimodal models
⚡ ONNX / TensorRT optimization
🌐 Cloud deployment


📬 Contact
LinkedIn: [(https://www.linkedin.com/in/go2mansirajput)]
Email: [mansiworkinghere@gmail.com]

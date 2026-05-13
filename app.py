import streamlit as st
from PIL import Image
from blip_model import generate_caption, ask_question
from llava_api import query_llava

st.title("🧠 Vision-Language AI App")

uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image)

    model = st.selectbox("Choose Model", ["BLIP", "LLaVA"])

    if model == "BLIP":
        if st.button("Generate Caption"):
            st.write(generate_caption(image))

        question = st.text_input("Ask a question")

        if st.button("Answer (BLIP)"):
            if question:
                st.write(ask_question(image, question))

    else:
        prompt = st.text_input("Ask anything")

        if st.button("Answer (LLaVA)"):
            if prompt:
                result = query_llava(image, prompt)

                if isinstance(result, list) and "generated_text" in result[0]:
                    st.success(result[0]["generated_text"])
                elif "error" in result:
                    st.error(result)
                else:
                    st.write(result)
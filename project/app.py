import streamlit as st
import os
from groq import Groq

# Configuration - Ensure you have your GROQ_API_KEY in your environment variables
client = Groq(api_key="YOUR_GROQ_API_KEY")

st.set_page_config(page_title="AI Fashion Stylist", page_icon="👗")

st.title("👗 AI Fashion Stylist")
st.subheader("Upload an item and let AI design your look")

# Sidebar for settings
with st.sidebar:
    st.header("Settings")
    model = st.selectbox("Choose Model", ["llama3-8b-8192", "llama3-70b-8192"])
    temperature = st.slider("Creativity Level", 0.0, 1.0, 0.7)

# Image Upload
uploaded_file = st.file_uploader("Upload a photo of a clothing item...", type=["jpg", "jpeg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="Your Item", use_container_width=True)
    
    # Text input for context
    occasion = st.text_input("What's the occasion? (e.g., Wedding, Job Interview, Casual Brunch)")
    
    if st.button("Get Styling Advice"):
        with st.spinner("Consulting the fashion oracle..."):
            try:
                # In a real-world vision app, you'd send the image to a vision model.
                # Here, we'll prompt the user to describe the item if vision isn't integrated,
                # or simulate the stylist's logic.
                
                prompt = f"I have a clothing item for a {occasion}. Suggest 3 complete outfit ideas including shoes and accessories. Use a sophisticated, trendy tone."
                
                completion = client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": "You are a professional high-fashion stylist."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=temperature,
                )
                
                st.markdown("### ✨ Stylist Recommendations")
                st.write(completion.choices[0].message.content)
                
            except Exception as e:
                st.error(f"Error: {e}")

else:
    st.info("Please upload an image to get started.")
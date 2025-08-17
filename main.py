# Import labraries
import streamlit as st
from pathlib import Path
import google.generativeai as genai
import os
from google.generativeai import types

from api_key import google_gemini_key


# Set the page configuration
st.set_page_config(
    page_title="Vital Image Analysis",page_icon=":robot", layout="wide")

# Set the logo
st.image("hospital_logo.png", width=150)

# Set the title of the app    
st.title("🩺Vital🫀Image🩻Analysis💊")

# Set the subtitle of the app
st.subheader("An application to analyze medical images using AI")

# Sidebar for navigation
st.sidebar.title("Navigation")
st.sidebar.markdown("Select an option below:")
st.sidebar.markdown("- [Upload Image](#upload-image)\n- [Analyze Image](#analyze-image)")

# Upload the file
uploaded_file = st.file_uploader("Upload a medical image for medical analysis", type=["jpg", "jpeg", "png", "gif"])

def analyze_image(uploaded_file):
    # Initialize client
    #client= genai.client(api_key=google_gemini_key)
    genai.configure(api_key=google_gemini_key)

    #model = "gemma-3-4b-it"  # You can also try gemini-1.5-pro
    model = genai.GenerativeModel("gemini-2.5-pro")

    prompt = "As a highly skilled medical practitioner specializing in image analysis, you are tasked with examining a medical images for a renowned hospital. \n" \
    "Your expertise is crucial in identifying any anomalies, diseases, or helath issues that may be present in the images. \n" \
    "Your responsibilities  include: \n" \
    "1. Detailed Analysis: Thoroughly analyze the eacg medical image, focusing on identifying any abnormalities, diseases, or health issues. \n" \
    "2. Clear Reporting: Provide a clear and concise report of your findings, highlighting any significant observations or concerns. \n" \
    "3. Professionalism: Maintain a high level of professionalism in your analysis and reporting, ensuring that your findings are accurate and reliable. \n" \
    "4. Recommendations: If applicable, provide recommendations for further action or treatment based on your analysis. \n" \
    "5. Treatment Suggestions: If appropriate, recommend possible treatment options or interventions. \n" \
    "Important Notes: \n" \
    "1. Scope of Response: Only respond with the analysis and findings related to the medical image. \n" \
    "2. Clarity of Image: In cases where the image is unclear or of low quality, acknowledge the limitations and provide a best-effort analysis. \n" \
    "3. Disclaimer: Accompany your analysis with disclaimer:Consult the doctor before making any medical decisions based on this analysis. \n"

    image_data = uploaded_file.read()

    # Generate response
    response = model.generate_content(
        [
            prompt,
            {"mime_type": uploaded_file.type, "data": image_data},
        ]
    )
   

    return response.text


# Submit button
if st.button("Generate Analysis"):
    if uploaded_file is not None:
        st.success("File uploaded successfully!")
        # Display the uploaded image
        st.image(uploaded_file, caption="Uploaded Image")
        with st.spinner("Generating your report..."):
            output = analyze_image(uploaded_file)
            st.success("✅ Analysis Generated Successfully!")
            st.markdown("---")
            st.markdown("### 📝 Your Analysis is as follows:")
            st.markdown(output)
    else:
        st.error("Please upload a valid image file.")
    


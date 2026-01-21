"""
Plant Disease Prediction CNN Application
This Streamlit app allows users to upload plant leaf images and predict disease types
using a pre-trained Convolutional Neural Network model.

Author: Your Name
Version: 1.0
"""

import os
import json
import logging
from PIL import Image
from typing import Dict, Tuple

import numpy as np
import tensorflow as tf
import streamlit as st

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Get working directory and model path
working_dir = os.path.dirname(os.path.abspath(__file__))
model_path = f"{working_dir}/trained_model/plant_disease_prediction_model.h5"
class_indices_path = f"{working_dir}/class_indices.json"

# Load the pre-trained model with error handling
try:
    model = tf.keras.models.load_model(model_path)
    logger.info("Model loaded successfully")
except FileNotFoundError:
    logger.error(f"Model file not found at {model_path}")
    st.error("⚠️ Model file not found. Please ensure the trained model is in the correct location.")
    st.stop()
except Exception as e:
    logger.error(f"Error loading model: {str(e)}")
    st.error(f"⚠️ Error loading model: {str(e)}")
    st.stop()

# Load class indices (disease names) with error handling
try:
    with open(class_indices_path, 'r') as f:
        class_indices = json.load(f)
    logger.info("Class indices loaded successfully")
except FileNotFoundError:
    logger.error(f"Class indices file not found at {class_indices_path}")
    st.error("⚠️ Class indices file not found.")
    st.stop()
except json.JSONDecodeError:
    logger.error("Error decoding class indices JSON")
    st.error("⚠️ Error reading class indices file.")
    st.stop()


def load_and_preprocess_image(image_path, target_size: Tuple[int, int] = (224, 224)) -> np.ndarray:
    """
    Load and preprocess an image for model prediction.
    
    Args:
        image_path: Path to the image file
        target_size: Target image size as (height, width)
    
    Returns:
        Preprocessed image array ready for model prediction
    
    Raises:
        IOError: If image cannot be loaded
    """
    try:
def predict_image_class(model, image_path, class_indices: Dict) -> Tuple[str, float]:
    """
    Predict the disease class of a plant leaf image.
    
    Args:
        model: Trained TensorFlow model
        image_path: Path to the image file
        class_indices: Dictionary mapping class indices to disease names
    
    Returns:
        Tuple of (predicted_class_name, confidence_score)
    """
    try:
        preprocessed_img = load_and_preprocess_image(image_path)
        
        # Make prediction
        predictions = model.predict(preprocessed_img, verbose=0)
        
        # Get predicted class index and confidence
        predicted_class_index = np.argmax(predictions, axis=1)[0]
        confidence = float(np.max(predictions)) * 100
        
        # Get predicted class name
        predicted_class_name = class_indices[str(predicted_class_index)]
        
        logger.info(f"Prediction: {predicted_class_name} (Confidence: {confidence:.2f}%)")
        return predicted_class_name, confidence
        
    except Exception as e:
        logger.error(f"Error during prediction: {str(e)}")
        rais
        # Resize the image
        img = img.resize(target_size)
        
        # Convert the image to a numpy array
        img_array = np.array(img)
def main():
    """Main Streamlit application"""
    
    # Page configuration
    st.set_page_config(
        page_title="Plant Disease Classifier",
        page_icon="🌱",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Title and description
    st.title('🌱 Plant Disease Classifier')
    st.markdown("""
        ### Predict Plant Diseases Using AI
        Upload an image of a plant leaf to get an instant disease classification.
        This model uses a Convolutional Neural Network trained on the PlantVillage dataset.
    """)
    
    # Sidebar information
    st.sidebar.header("ℹ️ About")
    st.sidebar.markdown("""
        **Plant Disease Prediction CNN**
        
        This application uses a deep learning model to classify plant diseases
        from leaf images.
        
        - **Model**: Convolutional Neural Network (CNN)
        - **Dataset**: PlantVillage
        - **Input Size**: 224x224 RGB images
        - **Framework**: TensorFlow/Keras
    """)
    
    # Main content
    st.markdown("---")
    
    uploaded_image = st.file_uploader(
        "📤 Upload a plant leaf image",
        type=["jpg", "jpeg", "png"],
        help="Upload a JPG, JPEG, or PNG image of a plant leaf"
    )
    
    if uploaded_image is not None:
        # Display image
        image = Image.open(uploaded_image)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📸 Uploaded Image")
            resized_img = image.resize((250, 250))
            st.image(resized_img, use_column_width=True)
        
        with col2:
            st.subheader("🔍 Prediction Results")
            
            if st.button('🚀 Classify Image', key='classify_btn'):
                with st.spinner('🔄 Analyzing image...'):
                    try:
                        # Make prediction
                        prediction, confidence = predict_image_class(
                            model, 
                            uploaded_image, 
                            class_indices
                        )
                        
                        # Display results
                        st.success("✅ Classification Complete!")
                        st.markdown(f"### Predicted Disease: **{prediction}**")
                        st.markdown(f"### Confidence: **{confidence:.2f}%**")
                        
                        # Display confidence bar
                        st.progress(min(confidence / 100, 1.0))
                        
                    except Exception as e:
                        st.error(f"❌ Error during classification: {str(e)}")
                        logger.error(f"Prediction error: {str(e)}")
    else:
        st.info("👆 Please upload an image to get started!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center'>
            <p>🔬 Powered by TensorFlow & Streamlit</p>
            <p><small>For best results, use clear, well-lit images of plant leaves</small></p>
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main(path)
    predictions = model.predict(preprocessed_img)
    predicted_class_index = np.argmax(predictions, axis=1)[0]
    predicted_class_name = class_indices[str(predicted_class_index)]
    return predicted_class_name


# Streamlit App
st.title('Plant Disease Classifier')

uploaded_image = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

if uploaded_image is not None:
    image = Image.open(uploaded_image)
    col1, col2 = st.columns(2)

    with col1:
        resized_img = image.resize((150, 150))
        st.image(resized_img)

    with col2:
        if st.button('Classify'):
            # Preprocess the uploaded image and predict the class
            prediction = predict_image_class(model, uploaded_image, class_indices)
            st.success(f'Prediction: {str(prediction)}')

# Plant Disease Prediction with CNN - End-to-End Deep Learning Project

A comprehensive deep learning project that leverages Convolutional Neural Networks (CNN) to predict and classify plant diseases from images. This project includes model training, evaluation, and a user-friendly web interface built with Streamlit.

## Project Overview

This repository contains:
- **Model Training**: Complete CNN implementation using TensorFlow/Keras
- **Image Classification**: Automatic plant disease detection from uploaded images
- **Web Application**: Interactive Streamlit interface for real-time predictions
- **Dataset**: Using PlantVillage dataset from Kaggle

## Features

✅ End-to-end deep learning pipeline  
✅ Pre-trained CNN model for plant disease classification  
✅ Interactive web interface with Streamlit  
✅ Real-time image processing and predictions  
✅ Support for multiple plant disease classes  
✅ Easy deployment with Docker  
✅ Comprehensive error handling and logging  
✅ Production-ready code with documentation  

## Dataset

This project uses the **PlantVillage Dataset** from Kaggle:
- [PlantVillage Dataset on Kaggle](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset)
- Contains images of healthy and diseased plant leaves
- Multiple plant species with various disease categories

## Project Structure

```
plant-disease-prediction-cnn/
│
├── README.md                              # Project documentation
├── .gitignore                             # Git ignore file
├── LICENSE                                # MIT License
│
├── app/                                   # Web application
│   ├── main.py                           # Streamlit application (enhanced)
│   ├── requirements.txt                  # Python dependencies
│   ├── config.toml                       # Streamlit configuration
│   ├── credentials.toml                  # Credentials (keep secret)
│   ├── class_indices.json                # Mapping of class indices to disease names
│   ├── Dockerfile                        # Docker configuration
│   └── trained_model/                    # Pre-trained model directory
│       └── trained_model_link.txt        # Link to download the model
│
├── model_training_notebook/              # Jupyter notebooks
│   └── Plant_Disease_Prediction_CNN_Image_Classifier.ipynb
│
└── test_images/                          # Sample images for testing
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip or conda package manager
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/plant-disease-prediction-cnn.git
cd plant-disease-prediction-cnn
```

### Step 2: Create Virtual Environment

```bash
# Using venv
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
cd app
pip install -r requirements.txt
```

### Step 4: Download Pre-trained Model

The pre-trained model is available at:
[Download Plant Disease Prediction Model](https://drive.google.com/file/d/1rKh-IElSdHTqax7XdfSdZTn-r8T_qWPf/view?usp=drive_link)

Place the downloaded model file (`plant_disease_prediction_model.h5`) in:
```
app/trained_model/plant_disease_prediction_model.h5
```

## Usage

### Running the Streamlit Application

```bash
cd app
streamlit run main.py
```

The application will open in your default browser at `http://localhost:8501`

**How to use:**
1. Upload an image of a plant leaf (JPG, JPEG, or PNG)
2. Click the "Classify" button
3. View the predicted disease class with confidence score

### Model Training

To train your own model, use the Jupyter notebook:

```bash
jupyter notebook model_training_notebook/Plant_Disease_Prediction_CNN_Image_Classifier.ipynb
```

## Technologies & Libraries

- **TensorFlow/Keras**: Deep learning framework
- **NumPy**: Numerical computing
- **Pillow (PIL)**: Image processing
- **Streamlit**: Web application framework
- **Jupyter**: Interactive notebook environment

## Model Details

- **Architecture**: Convolutional Neural Network (CNN)
- **Input Size**: 224x224 RGB images
- **Output**: Disease classification probabilities
- **Preprocessing**: Image normalization to [0, 1] range

## Results

The model achieves high accuracy on the PlantVillage dataset with the ability to classify:
- Multiple plant species (Tomato, Potato, Corn, Grape, etc.)
- Various disease types (Early Blight, Late Blight, Septoria Leaf Spot, etc.)
- Healthy plant leaves

## Docker Deployment

Build and run the application in Docker:

```bash
cd app
docker build -t plant-disease-classifier .
docker run -p 8501:8501 plant-disease-classifier
```

Access the application at `http://localhost:8501`

## Code Enhancements

This version includes several improvements:
- ✅ Comprehensive error handling and logging
- ✅ Type hints for better code clarity
- ✅ Detailed docstrings for all functions
- ✅ Enhanced Streamlit UI with better layout and messaging
- ✅ Confidence score display for predictions
- ✅ Support for RGBA to RGB image conversion
- ✅ Better class organization with main() function
- ✅ Production-ready code practices

## File Descriptions

- **main.py**: Enhanced Streamlit web application with logging and error handling
- **class_indices.json**: Mapping between model output indices and disease names
- **config.toml**: Streamlit configuration settings
- **requirements.txt**: Python package dependencies
- **Dockerfile**: Container configuration for deployment

## Contributing

Contributions are welcome! Feel free to:
- Report issues
- Suggest improvements
- Submit pull requests
- Improve documentation

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Dataset provided by [PlantVillage](https://plantvillage.psu.edu/) through Kaggle
- Built with [TensorFlow](https://www.tensorflow.org/) and [Streamlit](https://streamlit.io/)
- Inspired by modern deep learning practices and agricultural AI

## Contact & Support

For questions, feedback, or support, please open an issue in the GitHub repository.

---

**Note**: Always ensure you have proper permissions before using this model for commercial purposes. Check the dataset and model licenses accordingly.


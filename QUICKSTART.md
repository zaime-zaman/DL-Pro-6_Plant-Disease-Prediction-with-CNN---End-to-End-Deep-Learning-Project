# Quick Start Guide

Get the Plant Disease Prediction application up and running in minutes!

## Prerequisites
- Python 3.8+
- pip or conda

## Installation (Windows)

```bash
# 1. Navigate to project directory
cd "D:\ML and DL Projects\DL Pro_6 Plant Disease Prediction with CNN - End to End Deep Learning Project\plant-disease-prediction-cnn-deep-leanring-project-main"

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
cd app
pip install -r requirements.txt

# 4. Download the model
# Download from: https://drive.google.com/file/d/1rKh-IElSdHTqax7XdfSdZTn-r8T_qWPf/view?usp=drive_link
# Place it in: app/trained_model/plant_disease_prediction_model.h5

# 5. Run the app
streamlit run main.py
```

## Installation (macOS/Linux)

```bash
# 1. Navigate to project directory
cd plant-disease-prediction-cnn

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
cd app
pip install -r requirements.txt

# 4. Download the model and place in app/trained_model/

# 5. Run the app
streamlit run main.py
```

## What's Included

✅ **README.md** - Comprehensive project documentation
✅ **.gitignore** - Proper git ignore configuration
✅ **LICENSE** - MIT License for your project
✅ **CONTRIBUTING.md** - Contributing guidelines
✅ **CHANGELOG.md** - Version history and changes
✅ **Enhanced main.py** - Production-ready Streamlit app with:
  - Error handling
  - Logging
  - Type hints
  - Better UI
  - Confidence scores
  - RGBA image support

## Next Steps

1. **Customize the project**
   - Update author name in main.py
   - Modify the title/description in README.md
   - Add your GitHub username to clone command

2. **Initialize Git**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Plant Disease Prediction CNN"
   git remote add origin https://github.com/yourusername/plant-disease-prediction-cnn.git
   git branch -M main
   git push -u origin main
   ```

3. **Test the application**
   - Use images from test_images/ folder
   - Upload your own plant leaf images
   - Verify predictions are working

## Troubleshooting

**Model not found error:**
- Ensure the model file is named correctly: `plant_disease_prediction_model.h5`
- Place it in: `app/trained_model/`

**Missing class_indices.json:**
- This file should be in the app/ directory
- Contains mapping of disease classifications

**Port already in use:**
- Change Streamlit port: `streamlit run main.py --server.port 8502`

## Support

For issues or questions, please check:
- README.md for detailed documentation
- CONTRIBUTING.md for contribution guidelines
- GitHub Issues for bug reports

Enjoy using Plant Disease Prediction CNN! 🌱

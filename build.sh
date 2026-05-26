#!/usr/bin/env bash
# Build script for Render deployment

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('stopwords')"

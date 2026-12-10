# Day 12 – NLP Basics and Text Classification

## Overview

This project implements an SMS Spam Classification system using Natural Language Processing and Machine Learning.

It uses TF-IDF to convert text messages into numerical features and Multinomial Naive Bayes to classify messages as spam or ham.

The trained model is deployed using FastAPI.

## Topics Covered

- Natural Language Processing (NLP)
- Text Cleaning
- Lowercasing and Punctuation Removal
- Stop Word Removal
- Tokenization
- Bag of Words
- TF-IDF
- Naive Bayes Classification
- Logistic Regression (concepts)
- Spam Detection
- Sentiment Analysis (concepts)
- Precision, Recall and F1-score
- Word Embeddings and Transformers (concepts)

## Dataset

UCI SMS Spam Collection dataset.

The dataset contains SMS messages labelled as:
- Spam
- Ham (legitimate messages)

Dataset source: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

## Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- FastAPI
- Uvicorn
- Joblib

## Project Structure

```text
day12/
├── __init__.py
├── text_utils.py
├── train_model.py
├── main.py
├── spam_model.joblib
├── requirements.txt
└── README.md
```

## Implementation

### 1. Text Preprocessing

- Converted text into lowercase.
- Removed punctuation and numbers.
- Removed English stop words.
- Tokenized messages.

### 2. Feature Extraction

Used TfidfVectorizer to convert text messages into numerical features.

### 3. Model Training

Trained a Multinomial Naive Bayes classifier using the SMS Spam dataset.

### 4. Model Evaluation

Evaluated the classifier using:
- Accuracy
- Precision
- Recall
- F1-score

Actual evaluation results are printed when the training script runs.

### 5. Model Deployment

Saved the trained model using Joblib and deployed it through FastAPI.

### 6. API Development

Created a POST `/classify-text` endpoint that accepts a message and returns:
- Prediction
- Message tag
- Confidence
- Model version

## How to Run

### Install Dependencies

```bash
uv pip install -r day12/requirements.txt
```

### Train the Model

```bash
python -m day12.train_model
```

### Run FastAPI

```bash
python -m uvicorn day12.main:app --reload
```

### Test API

Open:

http://127.0.0.1:8000/docs

Use POST `/classify-text` to test messages.

## Conclusion

Successfully built an NLP-based SMS Spam Classifier using TF-IDF and Naive Bayes and deployed it using FastAPI. The application accepts text messages and returns spam or ham predictions.

# SMS Spam Detection Using Machine Learning

## About the Project
This project uses Machine Learning to classify SMS messages as Spam or Normal (Ham).

## Problem Statement
Spam messages containing unwanted advertisements, fraudulent offers, and suspicious content can affect mobile users. This project aims to automatically classify messages using Machine Learning.

## Objectives
- Collect SMS data
- Clean and preprocess data
- Perform Exploratory Data Analysis
- Convert text into numerical features using TF-IDF
- Train a Naive Bayes classifier
- Evaluate the model
- Develop an interactive application

## Dataset
SMS Spam Collection Dataset from UCI Machine Learning Repository.

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

## Technologies
- Python
- Google Colab
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Streamlit

## Algorithm
Multinomial Naive Bayes is used for text classification.

TF-IDF converts text messages into numerical features.

## Evaluation
The model is evaluated using Accuracy, Precision, Recall, F1 Score, and Confusion Matrix.

## Application
Users can enter an SMS message and the application predicts whether it is Spam or Normal.

## How to Run

Install dependencies:

pip install -r requirements.txt

Start the application:

streamlit run app.py

## Files
- SMS_Spam_Detection_ML_Project.ipynb: Notebook containing ML workflow
- app.py: Application
- spam_model.pkl: Trained model
- tfidf_vectorizer.pkl: TF-IDF vectorizer
- requirements.txt: Required libraries

## Future Scope
- Improve model accuracy
- Detect suspicious links
- Add more training data
- Support multiple languages
- Deploy online

## Disclaimer
This project is for educational purposes. Predictions are not guaranteed to be correct.

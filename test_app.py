import streamlit as st 
import pandas as pd 
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk 

nltk.download("vader_lexicon")

st.title("Amazon Product Review Analysis")

# Load Data 
df = pd.read_csv("data/amazon_reviews.csv")

# clean 
df = df.dropna(subset=["Review", "Sentiment"])

# Feature Engineering 
df["review_length"] = df["Review"].apply(len)


# Sentiment Analysis 
sia = SentimentIntensityAnalyzer()
df["sentiment_score"] = df["Review"].apply(
    lambda x: sia.polarity_scores(x)["compound"]
)



st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Sentiment Distribution (from Dataset)")
st.bar_chart(df["Sentiment"].value_counts())

st.subheader("Review Length Distribution")
st.bar_chart(df["review_length"].value_counts().head(20))

st.subheader("VADER Sentiment Score Distribution")
st.bar_chart(df["sentiment_score"].round(1).value_counts())
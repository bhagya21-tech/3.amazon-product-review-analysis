import sys 
import os 
import streamlit as st

sys.path.append(os.path.abspath("src"))

from data_loader import load_data
from data_cleaning import clean_data
from sentiment_analysis import add_sentiment 
from eda import rating_distribution, review_length_vs_rating

st.title("Amazon Product Review Analysis")

df = load_data('data/amazon_reviews.csv')
df = clean_data(df) 
df = add_sentiment(df)


st.subheader("Data Preview")
st.dataframe(df.head())

st.subheader("Rating Distribution")
rating_distribution(df)

st.subheader("Review Length vs Rating")
review_length_vs_rating(df)

st.subheader("Sentiment Breakdown")
st.bar_chart(df['sentiment'].value_counts())


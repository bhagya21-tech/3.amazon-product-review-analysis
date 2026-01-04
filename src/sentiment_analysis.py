import nltk 
from nltk.sentiment import SentimentIntendityAnalyzer

nltk.download('vader_lexicon')

def add_sentiment(df):
    sia = SentimentntensityAnalyzer() 
    
    df['sentiment_score'] = df['review_text'].apply(
        lambda x: sia.polarity_scores(x)['compound']
    )
    
    df['sentiment'] = df['sentiment_score'].apply(
        lambda x: 'Positive' if x > 0 else 'Negative'
    )
    
    return df




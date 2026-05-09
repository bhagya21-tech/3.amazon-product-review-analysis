# Amazon Product Review Analysis 📦 ✨ 

## Overview 
This Project analyzes Amazon Product reviews to understand customer satisfaction, review behavior, and sentiment patterns using Python. 
The goal is to extract meaningful insights from real-world reiew data and present them through visualizations and a simple interactive dashboard.
---

## Objectives 
- Analyze rating distribution across products 
- Study the relationship between ratings and review length 
- Perform basic sentiment analysis on customer reviews 
- Build a simple Streamlit dashboard for visulization

---

## Dataset 
- Source: Kaggle (Amazon Product Reviews Dataset)
- File used: `amazon_reviews.csv`

# Key columns 

- `review_text` - Customer review content 
-  `rating` - Product rating (1 to 5) 


## Project Structure 

```python
amazon-product-review-analysis/
|
├──data/
|  └──amazon_reviews.csv
| 
├──src/
| ├──data_loader.py
| ├──data_cleaning.py
| ├──eda.py
| ├──sentiment_analysis.py
|
├──app.py
├──requirements.txt
├──README.md
```
---

## Tools & Libraries

- Python 
- Pandas, NumPy
- Matplotlib, Seaborn 
- NLTK (VADER Sentiment Analyzer) 
- Streamlit

--- 

## Key Steps Performed 

1. Loaded and cleaned raw review data 
2. Handled missing values and converted ratings 
3. Engineered new features like review length
4. Performed exploratory data analysis (EDA)
5. Applied ruled-based sentiment analysis 
6. Built  a Sgtreamlit dashboard for visualization

--- 

## Key Insights 

- Most customers give 4 or 5-star ratings 
- Negative reviews are generally longer than positive ones 
- Sentiment score strongly correlates with rating values 
- Review length increases as dissatisfaction increases

--- 

#```python
# How to run this Project 

1. Clone the repository 
git clone https://github.com/bhagya21-tech/amazon-product-review-analysis.git

2. Install dependencies 
pip install -r requirements.txt 

3. Run the streamlit app 
streamlit run app.py


```

---




## Author 

**Bhagyashri Raut** 
Aspiring Data Analyst | Python | Data visualization 

---

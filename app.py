import streamlit as st
import requests as req
import pandas as pd
import numpy as np
import yfinance as yf
import praw as pr
import bs4
import vaderSentiment as vs
import transformers as tr
import plotly as pl
import math as m
from html import entities
import pytrends as pt
import matplotlib.pyplot as plt 
import seaborn as sns
plt.style.use("ggplot")
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
from tqdm import tqdm

st.title("Sublime Finance")
st.write("Our goal: Make alternative data analasis accesible to everyone.")



ticker = st.sidebar.text_input("Enter Ticker", "")
if ticker == "":
    st.sidebar.write("Please enter a ticker.")
    st.stop()
else:
    tab1, tab2 = st.tabs(["home", "news" ])
    with tab1:
        st.write("### " + ticker + "'s Stock History")
        choice = yf.Ticker(ticker)
        history = choice.history(period=f"{st.sidebar.slider('Enter number of years', 1, 20)}y")
        future_time_span = st.sidebar.slider('Enter number of days you would like to see the moving average of', 1, 20)
        history[future_time_span] = history['Close'].rolling(window=future_time_span).mean()
        st.sidebar.write("Would you like to see the close or volume?")
        close = st.sidebar.checkbox("Close")
        volume = st.sidebar.checkbox("Volume")
        if close and volume:
            st.line_chart(history[["Close", "Volume"]])
        elif volume:
            st.line_chart(history["Volume"])
        elif close:
            show_ma = st.sidebar.checkbox("Show Moving Average")
            if show_ma:
                st.line_chart(history[["Close", future_time_span]])
            else:
                st.line_chart(history["Close"])
        else:
            st.sidebar.write("Please select at least one option.")
        history['Velocity'] = history[future_time_span].diff()
        latest_velocity = history['Velocity'].iloc[-1] 
        if latest_velocity>0:
            st.metric(f"The ticker {ticker} is going up.", latest_velocity)
        else:
            st.metric(f"The ticker {ticker} is going down.", latest_velocity)
    
        from html import entities
        

        df = pd.read_csv(r'reddit_wsb_small.csv.gz')
        if 'id' not in df.columns:
            df['id'] = df.index.astype(str)
        example = df['title'][50]
        filtered_df = df[df['title'].str.contains(ticker, case=False, na=False)]


        max_rows = st.sidebar.slider(
            "How much data",
            min_value=10,
            max_value=max(10, len(filtered_df)),
            value=min(100, len(filtered_df)),
            step=10
        )
        filtered_df = filtered_df.head(max_rows)
        nltk.download('vader_lexicon', quiet=True)
        sia = SentimentIntensityAnalyzer()
        res = {}
        
        
        
        
        
        sia.lexicon['69  ig'] = 1000000000000000000000
        for i, row in tqdm(filtered_df.iterrows(), total=len(filtered_df)):
            text = row["title"]
            myid = row.get ("id", i)
            res[myid] = sia.polarity_scores(text)

        vaders = pd.DataFrame(res).T
        vaders = vaders.reset_index().rename(columns = {'index': 'id'})
        filtered_df = filtered_df.copy()
        filtered_df['id'] = filtered_df['id'].astype(str)
        vaders['id'] = vaders['id'].astype(str)
        vaders = vaders.merge(filtered_df, how = 'left', left_on = 'id', right_on = 'id')
        
        from transformers import AutoTokenizer
        from transformers import AutoModelForSequenceClassification
        from scipy.special import softmax
        model = f"cardiffnlp/twitter-roberta-base-sentiment"
        tokenizer = AutoTokenizer.from_pretrained(model)
        model = AutoModelForSequenceClassification.from_pretrained(model)

        def polarity(example):
            encoded_text = tokenizer(example, return_tensors="pt", truncation=True, max_length=512)
            output = model(**encoded_text)
            scores = output[0][0].detach().numpy()
            scores = softmax(scores)
            scores_dict = {
                'roberta_neg' : scores[0],
                'roberta_neu' : scores[1],
                'roberta_pos' : scores[2]
            }
            return scores_dict

        res = {}
        for i, row in tqdm(filtered_df.iterrows(), total=len(filtered_df)):
            try:
                text = row["title"]
                myid = row["id"]
                vader_result = sia.polarity_scores(text)
                vader_result_rename = {}
                for key, value in vader_result.items():
                    vader_result_rename[f"vader_{key}"] = value
                roberta_result = polarity(text)
                both_results = {**vader_result_rename, **roberta_result}
                res[myid] = both_results
            except RuntimeError:
                print(f'Skipping row {myid} because of RuntimeError')
            
        results_df = pd.DataFrame(res).T
        results_df = results_df.reset_index().rename(columns = {'index': 'id'}) 
        filtered_df = filtered_df.copy()
        filtered_df['id'] = filtered_df['id'].astype(str)
        results_df['id'] = results_df['id'].astype(str)
        results_df = results_df.merge(filtered_df, how = 'left', left_on = 'id', right_on = 'id')
        
        if not results_df.empty:
            average_compound = results_df['vader_compound'].mean()
            comp_score = int(average_compound * 100)
        else:
            comp_score = 0

        st.write(f"The overall sentiment score for {ticker} is {comp_score}")

        if comp_score >= 35:
            st.write('This stock is a very strong buy')
        elif comp_score >= 15:
            st.write('This stock is a strong buy')
        elif comp_score > 5:
            st.write('This stock is a buy')
        elif comp_score <= -35:
            st.write('This stock is a very strong sell')
        elif comp_score <= -15:
            st.write('This stock is a strong sell')
        elif comp_score < -5:
            st.write('This stock is a sell')
        else:
            st.write('This stock is a hold / neutral')

        with tab2:
            st.write(f"### Live news for {ticker}")
        
            search_obj = yf.Search(ticker, news_count=6)
            news_items = search_obj.news
        
            if not news_items:
                st.info("No news articles found for this ticker.")
            else:
                for article in news_items:
                    title = article.get('title', 'No title')
                    link = article.get('link', '#')
                    publisher = article.get('publisher', 'Unknown source')
                    
            for article in news_items:
                title = article.get('title', 'No title')
                link = article.get('link', '#')
                publisher = article.get('publisher', 'Unknown source')
                
                thumbnail_dict = article.get('thumbnail')
                thumb_url = None
                if thumbnail_dict and 'resolutions' in thumbnail_dict and thumbnail_dict['resolutions']:
                    thumb_url = thumbnail_dict['resolutions'][0].get('url')
                
                if thumb_url:
                    col1, col2 = st.columns([1, 4])
                    with col1:
                        st.image(thumb_url, use_container_width=True)
                    with col2:
                        st.markdown(f"**[{title}]({link})**")
                        st.caption(f"Source: {publisher}")
                else:
                    st.markdown(f"**[{title}]({link})**")
                    st.caption(f"Source: {publisher}")
                
                st.write("---")


        
# max wuz here -maxwell j. alipui 6/25/2026

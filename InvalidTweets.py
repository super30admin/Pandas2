'''
2 Problem 2 :Invalid Tweets ( https://leetcode.com/problems/invalid-tweets/ )
'''
import pandas as pd

def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    inValid = tweets['content'].str.len() > 15
    df = tweets[inValid]
    return df[['tweet_id']]
    
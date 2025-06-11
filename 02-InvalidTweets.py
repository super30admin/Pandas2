# Problem 2 - Invalid Tweets ( https://leetcode.com/problems/invalid-tweets/ )
import pandas as pd

def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    invalid = tweets['content'].str.len() > 15
    df = tweets[invalid]
    return df[['tweet_id']]
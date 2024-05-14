import pandas as pd

# Solution to Problem 1
def article_views(views: pd.DataFrame) -> pd.DataFrame:
    df = pd.DataFrame(columns=["id"])
    s = views[views["author_id"]==views["viewer_id"]]["author_id"].drop_duplicates()
    df["id"] = sorted(s)
    return df

# Solution to Problem 2
def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    s = tweets["content"].apply(lambda x: True if len(x)>15 else False)
    return pd.DataFrame(tweets[s]["tweet_id"])

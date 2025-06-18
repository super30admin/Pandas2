'''
Pandas2
1 Problem 1 : Article Views I ( https://leetcode.com/problems/article-views-i/ )
'''
import pandas as pd

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    df = views[views['author_id'] == views['viewer_id']]
    df.drop_duplicates(subset = ['author_id'] , inplace = True)
    df = df.sort_values(by = ['author_id'] , inplace = False)
    df = df[['author_id']]
    return df.rename(columns = {'author_id' : 'id'})
   
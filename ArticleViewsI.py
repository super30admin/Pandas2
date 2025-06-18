'''
Pandas2

1 Problem 1 : Article Views I ( https://leetcode.com/problems/article-views-i/ )
'''

import pandas as pd

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    views = views[views['author_id'] == views['viewer_id']].drop_duplicates(subset='author_id').sort_values(by='author_id')
    return views[['author_id']].rename(columns={'author_id':'id'})
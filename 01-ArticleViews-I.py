# Problem 1 - Article Views I ( https://leetcode.com/problems/article-views-i/ )
import pandas as pd

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    # Approach 1
    df = views[views['author_id'] == views['viewer_id']]
    df.sort_values(by = ['author_id'], inplace = True)
    df1 = df.drop_duplicates(subset = ['author_id'], inplace = False)
    df1 = df1[['author_id']]
    return df1.rename(columns = {'author_id' : 'id'})

    # Approach 2
    df = views[views['author_id'] == views['viewer_id']]
    df = df['author_id'].unique()
    df = pd.DataFrame(df, columns = ['id'])
    return df.sort_values(by = ['id'])
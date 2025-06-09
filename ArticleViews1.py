import pandas as pd

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    df = views[views['author_id']==views['viewer_id']]
    df1 = df.drop_duplicates(subset = ['author_id'], inplace = False)
    df1.sort_values(by = ['author_id'], inplace = True)
    return df1[['author_id']].rename(columns = {'author_id':'id'})
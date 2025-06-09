import pandas as pd

def article_views(views: pd.DataFrame) -> pd.DataFrame:
    condition = views[views['author_id'] == views['viewer_id']].drop_duplicates(subset=['author_id'])
    condition = condition.rename(columns={'author_id': 'id'})

    result = condition['id'].sort_values()

    return pd.DataFrame(result)
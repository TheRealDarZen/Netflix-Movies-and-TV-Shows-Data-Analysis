import pandas as pd

def convert_to_min(duration):
    # print(duration, type(duration))
    if type(duration) is str and 'min' in duration:
        return int(duration.split(' ')[0])
    else:
        return pd.NA

def convert_to_seasons(duration):
    if type(duration) is str and 'Season' in duration:
        return int(duration.split(' ')[0])
    else:
        return pd.NA

def add_duration(df):
    df['duration_min'] = df['duration'].apply(convert_to_min)
    df['duration_s'] = df['duration'].apply(convert_to_seasons)
    return df

# Lines 307, 5968

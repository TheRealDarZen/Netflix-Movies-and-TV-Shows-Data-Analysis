import pandas as pd
import preprocessing as prep

PATH_TO_DATA = 'data'
FILENAME = 'netflix_titles.csv'

if __name__ == '__main__':
    df = pd.read_csv(f'{PATH_TO_DATA}/{FILENAME}', index_col=0, quotechar='"', engine='python')

    print(df.shape)
    print(df['duration'].tail(5))
    print(df['duration'].isna().sum())

    df = prep.add_duration(df)

    print(df.head())





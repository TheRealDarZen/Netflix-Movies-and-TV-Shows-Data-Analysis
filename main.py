import pandas as pd

PATH_TO_DATA = 'data'
FILENAME = 'netflix_titles.csv'

if __name__ == '__main__':
    df = pd.read_csv(f'{PATH_TO_DATA}/{FILENAME}', index_col=0)


import pandas as pd
import preprocessing as prep
import plotting as pl

PATH_TO_DATA = 'data'
FILENAME = 'netflix_titles.csv'

if __name__ == '__main__':
    df = pd.read_csv(f'{PATH_TO_DATA}/{FILENAME}', index_col=0, quotechar='"', engine='python')

    print(df.shape)
    print(df['release_year'].tail(5))

    df = prep.add_duration(df)

    print(df.head())

    print(df.columns)

    # Plotting
    pl.plot2d_avg(df[df['type'] == 'Movie'], 'release_year', 'duration_min',
                  "Average movie duration per release year", "avg_movie_duration_per_year", 'bar')

    pl.plot2d_dist(df[df['type'] == 'Movie'], 'duration_min', 'Movie length distribution', "movie_length_dist"
                   , plot_type='both')

    pl.plot2d_compare_attr_count(df, 'release_year', 'type', 'Movies vs TV shows released per year', 'tv_show_vs_movie_per_year')



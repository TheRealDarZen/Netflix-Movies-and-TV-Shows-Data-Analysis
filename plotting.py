import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

def plot2d_avg(df, X_axis_col, Y_axis_col, name, save_name, plot_type='plot', trendline=False):
    df_plot = df.groupby(X_axis_col)[Y_axis_col].mean().reset_index()
    X_axis = df_plot[X_axis_col].astype(float)
    Y_axis = df_plot[Y_axis_col].astype(float)

    if plot_type == 'plot':
        plt.plot(X_axis, Y_axis)
    elif plot_type == 'scatter':
        plt.scatter(X_axis, Y_axis)
    elif plot_type == 'bar':
        plt.bar(X_axis, Y_axis)
    else:
        raise Exception('Invalid plot type')
    plt.title(name)
    plt.xlabel(X_axis_col)
    plt.ylabel(Y_axis_col)

    if trendline:
        print(X_axis.dtype, Y_axis.dtype)
        z = np.polyfit(X_axis, Y_axis, 1)
        p = np.poly1d(z)
        plt.plot(X_axis, p(X_axis), color='red', linestyle='--', label='Trend')
        plt.legend()

    plt.savefig(f'plots/{save_name}.png')
    plt.close()

def plot2d_dist(df, X_axis_col, name, save_name, bins='auto', plot_type='kde'):
    X_axis = df[X_axis_col].dropna()

    if plot_type == 'hist':
        plt.hist(X_axis, bins=bins)
    elif plot_type == 'kde':
        sns.kdeplot(X_axis)
    elif plot_type == 'both':
        sns.histplot(X_axis, bins=bins, kde=True)

    plt.title(name)
    plt.xlabel(X_axis_col)
    plt.ylabel('Density')
    plt.tight_layout()
    plt.savefig(f'plots/{save_name}.png')
    plt.close()

def plot2d_compare_attr_count(df, X_axis_col, Y_axis_col, name, save_name):
    unique_values = df[Y_axis_col].dropna().unique()

    for value in unique_values:
        df_filtered = df[df[Y_axis_col] == value]
        df_plot = df_filtered.groupby(X_axis_col)[Y_axis_col].count().reset_index()
        X_axis = df_plot[X_axis_col].astype(float)
        Y_axis = df_plot[Y_axis_col].astype(float)
        plt.plot(X_axis, Y_axis, label=value)

    plt.title(name)
    plt.xlabel(X_axis_col)
    plt.ylabel(f'Count of {Y_axis_col}')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'plots/{save_name}.png')
    plt.close()

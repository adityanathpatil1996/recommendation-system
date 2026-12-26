import pandas


movie_columns = [
    "movie_id",
    "title",
    "genres"
]


def load_movies():
    movies = pandas.read_csv(
        "data/movies.dat",
        sep="::",
        names=movie_columns,
        engine="python",
        encoding="latin-1"
    )

    return movies

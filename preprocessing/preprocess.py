import pandas


def check_missing_values(dataframe):
    missing_values = dataframe.isnull().sum()

    return missing_values


def check_duplicates(dataframe):
    duplicate_count = dataframe.duplicated().sum()

    return duplicate_count


def extract_release_year(movies):
    movies["release_year"] = movies["title"].str.extract(
        r"\((\d{4})\)$"
    )

    movies["release_year"] = pandas.to_numeric(
        movies["release_year"],
        errors="coerce"
    ).astype("Int64")

    return movies


def encode_movie_genres(movies):
    genre_features = movies["genres"].str.get_dummies(
        sep="|"
    )

    return genre_features


def create_movie_features(movies, genre_features):
    movie_features = pandas.concat(
        [
            movies[["movie_id", "title", "release_year"]],
            genre_features
        ],
        axis=1
    )

    return movie_features


def preprocess_data(movies):
    missing_values = check_missing_values(movies)

    if missing_values.sum() > 0:
        raise ValueError("Missing values found in movies.")

    duplicate_count = check_duplicates(movies)

    if duplicate_count > 0:
        raise ValueError("Duplicate records found in movies.")

    movies = extract_release_year(movies)

    genre_features = encode_movie_genres(movies)

    movie_features = create_movie_features(
        movies,
        genre_features
    )

    return movie_features

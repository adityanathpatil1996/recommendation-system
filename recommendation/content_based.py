import numpy
import pandas
from sklearn.metrics.pairwise import cosine_similarity


def calculate_movie_similarity(movie_features):
    genre_features = movie_features.drop(
        columns=[
            "movie_id",
            "title",
            "release_year"
        ]
    )

    similarity_matrix = cosine_similarity(genre_features)

    return similarity_matrix


def get_movie_index(movie_features, movie_id):
    matching_condition = movie_features["movie_id"] == movie_id

    matching_movies = movie_features[
        matching_condition
    ]

    movie_index = matching_movies.index[0]

    return movie_index


def get_similar_movies(
    movie_features,
    similarity_matrix,
    movie_index,
    number_of_recommendations=10
):
    movie_similarities = similarity_matrix[movie_index]

    movie_indices = numpy.arange(
        len(movie_similarities)
    )

    other_movie_indices = movie_indices[
        movie_indices != movie_index
    ]

    other_movie_similarities = movie_similarities[
        other_movie_indices
    ]

    sorted_indices = numpy.argsort(
        other_movie_similarities
    )

    sorted_indices = sorted_indices[::-1]

    recommended_movie_indices = other_movie_indices[
        sorted_indices
    ]

    recommended_movie_indices = recommended_movie_indices[
        :number_of_recommendations
    ]

    recommended_movies = movie_features.iloc[
        recommended_movie_indices
    ]

    return recommended_movies


def recommend_movies_by_genres(
    selected_genres,
    movie_features,
    number_of_recommendations=10
):
    genre_features = movie_features.drop(
        columns=[
            "movie_id",
            "title",
            "release_year"
        ]
    )

    user_profile = {}

    for genre in selected_genres:
        user_profile[genre] = 1

    user_profile = pandas.Series(user_profile)

    user_profile = user_profile.reindex(
        genre_features.columns,
        fill_value=0
    )

    user_similarities = cosine_similarity(
        [user_profile],
        genre_features
    )

    user_similarities = user_similarities.flatten()

    sorted_movie_indices = numpy.argsort(
        user_similarities
    )

    sorted_movie_indices = sorted_movie_indices[::-1]

    sorted_movie_indices = sorted_movie_indices[
        :number_of_recommendations
    ]

    recommended_movies = movie_features.iloc[
        sorted_movie_indices
    ]

    return recommended_movies

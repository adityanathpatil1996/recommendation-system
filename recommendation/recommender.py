from preprocessing.load_data import load_movies
from preprocessing.preprocess import preprocess_data
from recommendation.content_based import (
    calculate_movie_similarity,
    get_movie_index,
    get_similar_movies,
    recommend_movies_by_genres
)


def initialize_similarity_matrix(movie_features):
    similarity_matrix = calculate_movie_similarity(
        movie_features
    )

    return similarity_matrix


def recommend_similar_movies(
    movie_features,
    similarity_matrix,
    movie_id,
    number_of_recommendations=10
):
    movie_index = get_movie_index(
        movie_features,
        movie_id
    )

    recommended_movies = get_similar_movies(
        movie_features,
        similarity_matrix,
        movie_index,
        number_of_recommendations
    )

    return recommended_movies


def recommend_movies_from_genres(
    selected_genres,
    movie_features,
    number_of_recommendations=10
):
    recommended_movies = recommend_movies_by_genres(
        selected_genres,
        movie_features,
        number_of_recommendations
    )

    return recommended_movies


def initialize_recommender():
    movies = load_movies()

    movie_features = preprocess_data(movies)

    return movie_features


def display_menu():
    print("\nMovie Recommendation System")
    print("1. Find movies similar to a movie")
    print("2. Get recommendations based on genres")
    print("3. Exit")


def get_user_choice():
    while True:
        choice = input(
            "\nEnter your choice: "
        ).strip()

        if not choice:
            print("Please enter a menu option.")
            continue

        return choice


def get_movie_name():
    while True:
        movie_name = input(
            "\nEnter movie name: "
        ).strip()

        if not movie_name:
            print("Movie name cannot be empty.")
            continue

        return movie_name


def search_movie(movie_features, movie_name):
    matching_movies = movie_features[
        movie_features["title"].str.contains(
            movie_name,
            case=False,
            na=False
        )
    ]

    return matching_movies


def display_matching_movies(matching_movies):
    print("\nMatching movies:")

    print(
        matching_movies[
            ["movie_id", "title"]
        ].to_string(index=False)
    )


def select_movie(matching_movies):
    try:
        movie_id = int(
            input("\nEnter the movie ID: ")
        )

    except ValueError:
        print("Please enter a valid movie ID.")
        return None

    selected_movie = matching_movies[
        matching_movies["movie_id"] == movie_id
    ]

    if selected_movie.empty:
        print("Invalid movie ID.")
        return None

    return selected_movie


def get_available_genres(movie_features):
    genre_features = movie_features.drop(
        columns=[
            "movie_id",
            "title",
            "release_year"
        ]
    )

    available_genres = genre_features.columns.tolist()

    return available_genres


def display_available_genres(available_genres):
    print("\nAvailable genres:")

    for index, genre in enumerate(available_genres, start=1):
        print(f"{index}. {genre}")


def get_genre_choices():
    while True:
        genre_choices = input(
            "\nEnter at least three genre numbers separated by commas: "
        )

        genre_numbers = genre_choices.split(",")

        unique_genre_numbers = set(
            genre_number.strip()
            for genre_number in genre_numbers
        )

        if len(unique_genre_numbers) < 3:
            print("Please select at least three genres.")
            continue

        return genre_choices


def convert_genre_choices(genre_choices, available_genres):
    selected_genres = []

    genre_numbers = genre_choices.split(",")

    for genre_number in genre_numbers:
        try:
            genre_index = int(genre_number.strip()) - 1

        except ValueError:
            print("Please enter valid genre numbers.")
            return None

        if genre_index < 0 or genre_index >= len(available_genres):
            print("Invalid genre number.")
            return None

        selected_genre = available_genres[genre_index]

        if selected_genre in selected_genres:
            print("Duplicate genre selections are not allowed.")
            return None

        selected_genres.append(selected_genre)

    return selected_genres


def run_recommender():
    movie_features = initialize_recommender()

    similarity_matrix = initialize_similarity_matrix(
        movie_features
    )

    while True:
        display_menu()

        choice = get_user_choice()

        if choice == "1":
            movie_name = get_movie_name()

            matching_movies = search_movie(
                movie_features,
                movie_name
            )

            if matching_movies.empty:
                print("No matching movies found.")

            else:
                display_matching_movies(matching_movies)

                selected_movie = select_movie(
                    matching_movies
                )

                if selected_movie is None:
                    continue

                movie_id = selected_movie["movie_id"].iloc[0]

                recommended_movies = recommend_similar_movies(
                    movie_features,
                    similarity_matrix,
                    movie_id
                )

                print("\nRecommended movies:")
                print(
                    recommended_movies[
                        ["movie_id", "title"]
                    ].to_string(index=False)
                )

        elif choice == "2":
            available_genres = get_available_genres(
                movie_features
            )

            display_available_genres(available_genres)

            genre_choices = get_genre_choices()

            selected_genres = convert_genre_choices(
                genre_choices,
                available_genres
            )

            if selected_genres is None:
                continue

            recommended_movies = recommend_movies_from_genres(
                selected_genres,
                movie_features
            )

            print("\nRecommended movies:")
            print(
                recommended_movies[
                    ["movie_id", "title"]
                ].to_string(index=False)
            )

        elif choice == "3":
            print("Exiting recommendation system.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    run_recommender()

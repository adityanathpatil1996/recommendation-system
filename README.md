# Movie Recommendation System

A command-line movie recommendation system built with Python. It uses content-based filtering to recommend movies based on genre information from the MovieLens 1M dataset.

## Features

- Find movies similar to a selected movie.
- Get movie recommendations by selecting at least three preferred genres.
- Convert movie genres into binary features.
- Calculate movie similarity using cosine similarity.
- Search for movies by title.
- Validate user input and handle invalid selections.

## Recommendation Approach

This project uses **content-based filtering**. It does not use collaborative filtering, ratings, or TF-IDF.

### 1. Movie-based Recommendations

- Each movie's genres are converted into binary features.
- Cosine similarity is calculated between movie feature vectors.
- The system returns the ten movies with the highest similarity to the selected movie, excluding the selected movie itself.

### 2. Genre-based Recommendations

- The user selects at least three genres.
- A binary user-preference vector is created from the selected genres.
- Cosine similarity is calculated between the preference vector and movie feature vectors.
- The system returns the ten highest-scoring movies.

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn

## Project Structure

```text
recommendation-system/
├── data/
│   ├── README                 # Download separately
│   └── movies.dat             # Download separately
├── preprocessing/
│   ├── __init__.py
│   ├── load_data.py
│   └── preprocess.py
├── recommendation/
│   ├── __init__.py
│   ├── content_based.py
│   └── recommender.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Clone the Repository

Clone the project using Git:

```bash
git clone https://github.com/adityanathpatil1996/recommendation-system.git
```

Navigate into the project directory:

```bash
cd recommendation-system
```

Replace `YOUR_USERNAME` with your GitHub username.

## Dataset Setup

This project uses the **MovieLens 1M** dataset provided by GroupLens Research.

1. Visit the [MovieLens 1M dataset page](https://grouplens.org/datasets/movielens/1m/).
2. Download the `ml-1m.zip` archive and extract it.
3. Copy `movies.dat` into the project's `data/` directory.

The expected file location is:

```text
recommendation-system/data/movies.dat
```

The dataset is not included in this repository. Please review the dataset's included README and usage terms before using it. Redistribution requires separate permission.

## Installation

Create and activate a virtual environment from the project root.

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Application

From the project root, run:

```bash
python main.py
```

The application provides three options:

1. Find movies similar to a movie.
2. Get recommendations based on genres.
3. Exit.

## Scope and Limitations

- Recommendations are based on movie genres only.
- The system does not use user ratings or viewing history.
- Genre-based recommendations require at least three selected genres.
- The application runs in the terminal and does not include a web interface.

## Dataset Acknowledgement

The MovieLens dataset is provided by GroupLens Research at the University of Minnesota.

Harper, F. Maxwell, and Joseph A. Konstan. 2015. *The MovieLens Datasets: History and Context*. ACM Transactions on Intelligent Systems, 5(4), Article 19.
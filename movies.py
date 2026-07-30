
from collections import Counter

movies = [
    {"name": "Inception",       "genre": "Sci-Fi",    "views": 1500000, "rating": 4.8},
    {"name": "The Godfather",   "genre": "Crime",     "views": 1200000, "rating": 4.9},
    {"name": "Toy Story",       "genre": "Animation", "views": 900000,  "rating": 4.4},
    {"name": "Parasite",        "genre": "Thriller",  "views": 800000,  "rating": 4.6},
    {"name": "Interstellar",    "genre": "Sci-Fi",    "views": 1100000, "rating": 4.7},
    {"name": "The Room",        "genre": "Drama",     "views": 200000,  "rating": 2.5},
]

def most_viewed_movie(movies_list):
    return max(movies_list, key=lambda m: m["views"])

def movies_above_rating(movies_list, threshold=4.5):
    return [m for m in movies_list if m["rating"] > threshold]

def total_views(movies_list):
    return sum(m["views"] for m in movies_list)

def count_by_genre(movies_list):
    return Counter(m["genre"] for m in movies_list)

def sort_movies_by_rating(movies_list, descending=True):
    return sorted(movies_list, key=lambda m: m["rating"], reverse=descending)

def print_movie(movie):
    print(f'{movie["name"]}  | Genre: {movie["genre"]} | Views: {movie["views"]} | Rating: {movie["rating"]}')

def main():
    print("Most viewed movie:")
    mv = most_viewed_movie(movies)
    print_movie(mv)
    print("\nMovies with rating above 4.5:")
    for m in movies_above_rating(movies, 4.5):
        print_movie(m)
    print("\nTotal views across all movies:")
    print(total_views(movies))
    print("\nCount of movies in each genre:")
    for genre, count in count_by_genre(movies).items():
        print(f"{genre}: {count}")
    print("\nMovies sorted by rating (highest first):")
    for m in sort_movies_by_rating(movies):
        print_movie(m)

if __name__ == "__main__":
    main()

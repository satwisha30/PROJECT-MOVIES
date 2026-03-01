import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Create Sample Dataset
data = {
    'movie_title': [
        'Avengers',
        'Iron Man',
        'Captain America',
        'Thor',
        'Batman',
        'Superman',
        'Spiderman',
        'Hulk',
        'Doctor Strange',
        'Black Panther'
    ],
    'genre': [
        'action superhero',
        'action superhero tech',
        'action superhero patriot',
        'action superhero fantasy',
        'action superhero dark',
        'action superhero alien',
        'action superhero teen',
        'action superhero monster',
        'action superhero magic',
        'action superhero africa'
    ]
}
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Step 1: Create Sample Dataset
data = {
    'movie_title': [
        'Avengers',
        'Iron Man',
        'Captain America',
        'Thor',
        'Batman',
        'Superman',
        'Spiderman',
        'Hulk',
        'Doctor Strange',
        'Black Panther'
    ],
    'genre': [
        'action superhero',
        'action superhero tech',
        'action superhero patriot',
        'action superhero fantasy',
        'action superhero dark',
        'action superhero alien',
        'action superhero teen',
        'action superhero monster',
        'action superhero magic',
        'action superhero africa'
    ]
}

df = pd.DataFrame(data)

# Step 2: Convert text into feature vectors
cv = CountVectorizer()
count_matrix = cv.fit_transform(df['genre'])

# Step 3: Calculate similarity
similarity = cosine_similarity(count_matrix)

# Step 4: Recommendation function
def recommend(movie):
    movie = movie.lower()

    if movie not in df['movie_title'].str.lower().values:
        print("Movie not found")
        return

    index = df[df['movie_title'].str.lower() == movie].index[0]

    scores = list(enumerate(similarity[index]))

    sorted_scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print("\nRecommended Movies:\n")

    for i in sorted_scores[1:6]:
        print(df.iloc[i[0]]['movie_title'])

# Step 5: Test
recommend("Avengers")
import pickle
import streamlit as st
import pandas as pd
import requests

def get_placeholder_image():
    return (
        "data:image/svg+xml;charset=utf-8,"
        "<svg xmlns='http://www.w3.org/2000/svg' width='500' height='750'>"
        "<rect width='500' height='750' fill='%23e1e1e1'/>"
        "<text x='50%' y='50%' fill='%23666' font-family='Arial, sans-serif' font-size='36' text-anchor='middle' dominant-baseline='middle'>No Image</text>"
        "</svg>"
    )


def fetch_poster(movie_id):
    """Return poster URL, or a placeholder if the API call fails."""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        data = requests.get(url, timeout=5)
        data.raise_for_status()
        payload = data.json()
        poster_path = payload.get('poster_path')
        if not poster_path:
            return get_placeholder_image()
        return "https://image.tmdb.org/t/p/w500/" + poster_path
    except Exception:
        return get_placeholder_image()


def recommend(movie):
    matches = movies[movies['title'] == movie]
    if matches.empty:
        return [], []
    index = matches.index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters


st.header('Movie Recommender System')
# Load from available pickles in project root
movies_dict = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl','rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names,recommended_movie_posters = recommend(selected_movie)
    if not recommended_movie_names:
        st.error("Could not find recommendations for that title.")
        st.stop()
    poster_width = 240  # increase poster size
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0], width=poster_width)
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1], width=poster_width)

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2], width=poster_width)
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3], width=poster_width)
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4], width=poster_width)

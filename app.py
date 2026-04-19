import streamlit as st
import pickle
import pandas as pd
import requests

similarity = pickle.load(open('similarity.pkl','rb'))


def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=40e8f192e7c888e389b6e062617285c1&language=en-US".format(movie_id)
    data = requests.get(url)
    data = data.json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    return full_path

def recommand(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)),reverse=True,key=lambda x: x[1])[1:6]

    recommand_movie = []
    recommand_movies_posters = []
    for i in movie_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommand_movies_posters.append(fetch_poster(movie_id))
        recommand_movie.append(movies.iloc[i[0]].title)

    return recommand_movie, recommand_movies_posters

movies_dict = pickle.load(open('movies.pkl','rb'))
movies = pd.DataFrame(movies_dict)

st.title('Movie Recommendation System')

selected_movie_name = st.selectbox('How would you like to be connectes?',movies['title'].values)

if st.button('Show Recommendation'):
    names, posters = recommand(selected_movie_name)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:               
            st.image(posters[i], use_container_width=True)
            st.markdown(f"**{names[i]}**")

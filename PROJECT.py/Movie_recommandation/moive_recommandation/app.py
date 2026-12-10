import streamlit as st
import pickle
import requests

# Function to fetch movie poster from TMDB
def fetch_poster(movie_id):
    api_key = 'b31a81ba54ddc3228f758c0f5fb01c78' # Your valid API key
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"
    
    print(f"Fetching URL: {url}")
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        print(f"API response: {data}")
        
        poster_path = data.get('poster_path')
        if poster_path:
            full_path = f"https://image.tmdb.org/t/p/w500{poster_path}"
            print(f"Poster found: {full_path}")
        else:
            full_path = "https://via.placeholder.com/150"
            print("No poster path found.")
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        full_path = "https://via.placeholder.com/150"
    
    return full_path

# Load movie data
movies = pickle.load(open("movies_list.pkl", 'rb'))
similarity = pickle.load(open("similarity.pkl", 'rb'))
movies_list = movies['title'].values

st.header("Movie Recommender System")

# Dropdown to select a movie
selected_movie = st.selectbox("Select a movie from dropdown", movies_list)

# Recommendation function
def recommend(movie):
    try:
        index = movies[movies['title'] == movie].index[0]
        distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
        
        recommended_movies = []
        recommended_posters = []
        
        for i in distances[1:6]:
            movie_id = movies.iloc[i[0]].id # Get the movie ID from the data frame
            recommended_movies.append(movies.iloc[i[0]].title)
            recommended_posters.append(fetch_poster(movie_id))
        
        return recommended_movies, recommended_posters
    except IndexError:
        st.error("Movie not found in the dataset.")
        return [], []

# Show recommendations when button clicked
if st.button("Show Recommendations"):
    recommended_titles, recommended_posters = recommend(selected_movie)
    
    if recommended_titles:
        cols = st.columns(5)
        for col, title, poster in zip(cols, recommended_titles, recommended_posters):
            with col:
                st.text(title)
                st.image(poster, use_container_width=True) # Use `use_container_width`
    else:
        st.write("No recommendations to display.")
import streamlit as st
import pickle
import requests

def fetch_poster(movie_id):
    api_key='b31a81ba54ddc3228f758c0f5fb01c78'
    url=f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language-Us"
    print(f"Fetching  URL:{url}")
    try:
        response=requests.get(url,timeout=5)
        response.raise_for_status()
        date=response.json()
        print(f"API response:{date}")
        poster_path=data.get('poster_path')
        if (poster_path):
            full_path=f"https://image.tmbd.org/t/p/w500{poster_path}"
            print(f"poster found:{full_path}")
        else:
            full_path="https://via.placeholder.com/159"
            print("No poster path found.")
    except request.exception.RequestException as e:
        print(f"API request failed:{e}")
        full_path="https://via.placeholder.com/150"
    return full_path
movies=pickle.load(open("movies_list.pkl",'rb'))
similarity=pickle.load(open("similarity.pkl",'rb'))
movies_list=movies['title'].values
st.header("Movie Recommandation System") 
selected_movie=st.selectbox("Seect a movie from dropdown",movies_list)
def recommand(movie):
    try:
        index=movies[movies['title']==movie].index[0]
        distance=sorted(List(enumerate(similarity[index])),reverse=True,key=lambda x:x[1])
        recommanded_movies=[]
        recommanded_posters=[]
        for i in distance[1:6]:
            movie_id=movie.iloc[i[0]].id
            recommanded_movies.append(movies.iloc[i[0]].title)
            recommanded_posters.append(fetch_poster(movie_id)) 
        return recommanded_movies,recommanded_posters
    except IndexError:
        st.error("Movie not found in the daeset.")
        return [],[]
if st.button("show Recommanationa"):
    recommanded_titles,recommanded_posters=recommand(selected_movie)
    if recommand_titles:
            cols=st.columns(5)
            for col,title,poster in zip(cols,recommanded_titles,recommanded_posters):
                with col:
                    st.text(title)
                    st.image(poster,use_container_width=True)
    else:
        st.write("No recommandation to display.")           
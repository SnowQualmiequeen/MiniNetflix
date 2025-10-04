import streamlit as st

# ----------------- Movie Data ----------------- #
MOVIES = [
    {
        "title": "Mulan",
        "year": 2020,
        "genre": "Action",
        "poster": "https://tse2.mm.bing.net/th/id/OIP.EdV-oPMa0gsoy8Mv09th2wHaLH?rs=1&pid=ImgDetMain&o=7&rm=3",
        "synopis": "In Imperial China, Hua Mulan is an adventurous and active girl...",
        "url": "https://youtu.be/R-eFm--k21c?si=TzyDJNUzBk2SRG8L",
        "ratings": [4, 5, 3]
    },
    {
        "title": "Frozen 2",
        "year": 2019,
        "genre": "Animation",
        "poster": "https://tse1.mm.bing.net/th/id/OIP.zd8nCHRP1stvNSb8xF9fhQHaDy?rs=1&pid=ImgDetMain&o=7&rm=3",
        "synopis": "Frozen 2 follows Elsa, Anna, Kristoff, Olaf, and Sven as they embark...",
        "url": "https://youtu.be/eSLe4HuKuK0?si=uMKW9lDEF3gQHH56",
        "ratings": [5, 4]
    },
    {
        "title": "Minecraft Movie",
        "year": 2025,
        "genre": "Adventure",
        "poster": "https://image.tmdb.org/t/p/original/qCLxFlrs5htcc8se1AqhetHCraI.jpg",
        "synopis": "The Minecraft Movie follows the story of four misfits who are pulled into the Overworld...",
        "url": "https://youtu.be/wJO_vIDZn-I?si=VZIX7kjVHaWp3LDl",
        "ratings": [4]
    },
    {
        "title": "Kpop Demon Hunters",
        "year": 2025,
        "genre": "Fantasy",
        "poster": "https://images.genius.com/628142fd41179370e61ec9d4e55fb102.1000x1000x1.png",
        "synopis": "The story centers around Huntrix, a K-pop group composed of three talented members...",
        "url": "https://youtu.be/example",
        "ratings": []
    },
    {
        "title": "Inside Out 2",
        "year": 2024,
        "genre": "Comedy",
        "poster": "https://socalthrills.com/wp-content/uploads/2024/05/IO2poster2-scaled.jpg",
        "synopis": "Riley is a happy, hockey-loving 11-year-old Midwestern girl...",
        "url": "https://youtu.be/LEjhY15eCx0?si=WCWxdDj8ePG9kT0x",
        "ratings": [5, 5, 4]
    }
]

# ----------------- Streamlit UI Setup ----------------- #
st.set_page_config(page_title='Mini Netflix', layout='wide')
st.title('🎬 Mini Netflix')

# ----------------- Sidebar Filters ----------------- #
st.sidebar.header("🔍 Search & Filters")
query = st.sidebar.text_input("Search title or year", "")
year_filter = st.sidebar.slider("Year range", 2018, 2025, (2018, 2025))

# Genre filter
genres = list(set(movie["genre"] for movie in MOVIES))
selected_genre = st.sidebar.selectbox("Genre", ["All"] + genres)

# Sorting options
sort_option = st.sidebar.selectbox("Sort By", ["Default", "Year (Newest)", "Year (Oldest)", "Rating (Highest)", "Rating (Lowest)"])


# ----------------- Movie Filtering Logic ----------------- #
def search_movies(query, year_range, selected_genre):
    query_lower = query.lower()
    start_year, end_year = year_range
    return [
        movie for movie in MOVIES
        if (query_lower in movie['title'].lower() or query in str(movie['year']))
        and (selected_genre == "All" or movie["genre"] == selected_genre)
        and start_year <= movie['year'] <= end_year
    ]

# ----------------- Sorting Logic ----------------- #
def sort_movies(movies, sort_option):
    if sort_option == "Year (Newest)":
        return sorted(movies, key=lambda m: m["year"], reverse=True)
    elif sort_option == "Year (Oldest)":
        return sorted(movies, key=lambda m: m["year"])
    elif sort_option == "Rating (Highest)":
        return sorted(movies, key=lambda m: sum(m["ratings"]) / len(m["ratings"]) if m["ratings"] else 0, reverse=True)
    elif sort_option == "Rating (Lowest)":
        return sorted(movies, key=lambda m: sum(m["ratings"]) / len(m["ratings"]) if m["ratings"] else 0)
    return movies


# ----------------- Display Movies ----------------- #
filtered = search_movies(query, year_filter, selected_genre)
filtered = sort_movies(filtered, sort_option)

for movie in filtered:
    st.image(movie["poster"], use_container_width=True)
    st.subheader(f"{movie['title']} ({movie['year']}) - {movie['genre']}")

    st.caption(movie["synopis"])

    # Display Average Rating
    if movie["ratings"]:
        avg_rating = round(sum(movie["ratings"]) / len(movie["ratings"]), 1)
        st.markdown(f"⭐ **Average Rating:** {avg_rating} ({len(movie['ratings'])} votes)")
    else:
        st.markdown("⭐ **Average Rating:** No ratings yet")

    # User rating input
    new_rating = st.slider(f"Rate {movie['title']} (1–5)", 1, 5, key=f"slider_{movie['title']}")
    if st.button(f"Submit Rating for {movie['title']}", key=f"rate_btn_{movie['title']}"):
        movie["ratings"].append(new_rating)
        st.success(f"Thanks! You rated {movie['title']} a {new_rating}/5")

    # Watch button
    if st.button(f"▶ Play {movie['title']}", key=f"play_{movie['title']}"):
        st.video(movie["url"])

    st.markdown("---")

import requests

API_KEY = "7cd151e4-447c-47ee-985b-fd1048d1c95c"

def get_movie(title):
    url = f"http://www.omdbapi.com/?apikey={API_KEY}&t={title}"
    response = requests.get(url).json()

    if response.get("Response") == "False":
        return None

    return f"""
🎬 {response['Title']}
📅 {response['Year']}
⭐ IMDb: {response['imdbRating']}
🎭 {response['Genre']}

📝 {response['Plot']}
"""
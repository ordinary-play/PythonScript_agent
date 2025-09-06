import requests
from agent import config

def get_image(query):
    url = f"https://api.unsplash.com/search/photos?query={query}&client_id={config.UNSPLASH_ACCESS_KEY}"
    res = requests.get(url).json()
    if "results" in res and res["results"]:
        return res["results"][0]["urls"]["regular"]
    return None

def get_video(query):
    url = f"https://api.pexels.com/videos/search?query={query}&per_page=1"
    headers = {"Authorization": config.PEXELS_API_KEY}
    res = requests.get(url, headers=headers).json()
    if "videos" in res and res["videos"]:
        return res["videos"][0]["video_files"][0]["link"]
    return None

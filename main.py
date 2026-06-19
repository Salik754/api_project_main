import tkinter as tk
import requests
import random

# ---------------- API FUNCTIONS ---------------- #

def get_jikan_info(anime_name):

    url = f"https://api.jikan.moe/v4/anime?q={anime_name}&limit=1"

    data = requests.get(url, timeout=10).json()

    if len(data["data"]) == 0:
        return None

    anime = data["data"][0]

    title = anime["title"]
    episodes = anime["episodes"]
    score = anime["score"]

    return title, episodes, score


def get_kitsu_info(anime_name):

    url = f"https://kitsu.io/api/edge/anime?filter[text]={anime_name}"

    data = requests.get(url, timeout=10).json()

    if len(data["data"]) == 0:
        return None

    anime = data["data"][0]["attributes"]

    synopsis = anime["synopsis"]
    rating = anime["averageRating"]

    return synopsis, rating


# ---------------- MAIN SEARCH FUNCTION ---------------- #
        # Detailed report
        # Character spotlight
# ---------------- GUI ---------------- #
# Title
# Main Frame
# Anime Entry
# Report Type
# Checkbuttons
# Option Menu
# Search Button
# Output Title
# Text Widget
# Run Program

"""
Electronic Market Customer Purchasing Analysis & Movie Preprocessing Package

This package contains modular scripts to fetch, clean, and pre-process exchange rates, 
electronic sales dataset, and movie metadata.
"""

from .crawler import fetch_eur_usd_rates
from .cleaning import (
    clean_loyalty_member,
    filter_and_clean_movies,
    explode_movie_genres,
)

"""
Configuration file for the Atomberg Share of Voice Analysis Tool
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys (to be provided by user)
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
GOOGLE_CSE_ID = os.getenv('GOOGLE_CSE_ID')
SERPAPI_KEY = 'f387146380be56f083053e6d8af81603cfa7276ebbfbd3a5573a1c8c49f09f25'
YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')
TWITTER_BEARER_TOKEN = os.getenv('TWITTER_BEARER_TOKEN')
TWITTER_API_KEY = os.getenv('TWITTER_API_KEY')
TWITTER_API_SECRET = os.getenv('TWITTER_API_SECRET')
TWITTER_ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
TWITTER_ACCESS_TOKEN_SECRET = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')

# Search Configuration
SEARCH_TERMS = [
    "smart fan",
    "energy efficient fan",
    "BLDC fan",
    "atomberg fan",
    "smart ceiling fan",
    "IoT fan"
]

# Number of results to analyze per platform
N_RESULTS = {
    'google': 20,
    'youtube': 15,
    'instagram': 10,
    'twitter': 20
}

# Competitor brands to track
COMPETITORS = [
    "atomberg",
    "oriente",
    "havells",
    "bajaj",
    "usha",
    "crompton",
    "orient",
    "polycab"
]

# Platform-specific settings
PLATFORM_CONFIG = {
    'google': {
        'enabled': True,
        'max_results': N_RESULTS['google']
    },
    'youtube': {
        'enabled': True,
        'max_results': N_RESULTS['youtube']
    },
    'instagram': {
        'enabled': True,
        'max_results': N_RESULTS['instagram']
    },
    'twitter': {
        'enabled': True,
        'max_results': N_RESULTS['twitter']
    }
}

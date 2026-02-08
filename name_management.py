from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import pairwise_distances
import pandas as pd
from nltk.tokenize import word_tokenize
import nltk
# Only download if missing (avoids printing during conversation)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)


# user = user_name
# for when changing names
CN = ["rename", "switch", "change", "call"] # CN change name
NAME = ["call", "me", "change", "my", "name", "to", "please", "rename", "switch", "yes", "sure"]

import json
import os

# ---------------------------
# simple persistence helpers
# ---------------------------
PROFILE_PATH = './dataset/user_profile.json'
import json, os


# ---------------------------
# JSON LOAD / SAVE HELPERS
# ---------------------------

def load_profile(filepath=PROFILE_PATH):
    """Load profile JSON or return a default structure."""
    if not os.path.exists(filepath):
        return {"current_name": None, "names": []}
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"current_name": None, "names": []}  # fallback


def save_profile(profile, filepath=PROFILE_PATH):
    """Save JSON profile."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(profile, f, indent=2)


# ---------------------------
# NAME MANAGEMENT HELPERS
# ---------------------------

def save_new_name(name):
    """Adds name if new, sets it as current_name."""
    profile = load_profile()

    # Add to names list if not present
    if name not in profile["names"]:
        profile["names"].append(name)

    # Set current active name
    profile["current_name"] = name

    save_profile(profile)


def get_all_saved_names():
    """Returns all stored names as a Python list."""
    profile = load_profile()
    return profile.get("names", [])


def get_current_name():
    """Returns whichever name is currently active."""
    profile = load_profile()
    return profile.get("current_name")


# Save a new name and set as current
def save_name(new_name):
    profile = load_profile()

    # Append name to history if it's new
    if new_name not in profile["names"]:
        profile["names"].append(new_name)

    # Set as current active name
    profile["current_name"] = new_name

    return save_profile(profile)


# Optional helper: Get name history
def get_name_history():
    return load_profile().get("names", [])


def stored_name_response():
    """
    Checks if a stored name exists in the user profile.
    Returns a string response or None.
    """
    saved = get_all_saved_names()
    if saved:
        return f"You're {saved}, I have a great memory!"
    return None


def check_name_change(input):
    text_tokens = word_tokenize(input)
    if not set(text_tokens).isdisjoint(CN):
        return True
    else:
        return False

def name_change(input):
    text_tokens = word_tokenize(input)
    user_name = [i for i in text_tokens if not i.lower() in NAME and i.isalpha() and not i.lower() in stopwords.words('english')]
    user_name = (' ').join(user_name)
    return user_name

# dataset path
data_path = './dataset/name.csv'

def name_response(query, threshold):

    df = pd.read_csv(data_path)

    # TF-IDF
    tfidf_vec = TfidfVectorizer(analyzer='word')
    transformed_tfidf = tfidf_vec.fit_transform(df['Question']).toarray()
    data_frame_tfidf = pd.DataFrame(transformed_tfidf, columns = tfidf_vec.get_feature_names_out())

    # process query 
    input_tfidf = tfidf_vec.transform([query.lower()]).toarray()

    # cosine similarity
    cos = 1 - pairwise_distances(data_frame_tfidf, input_tfidf, metric = 'cosine')
    
    if cos.max() >= threshold:
        return 'RESPOND'
    else:
        return 'NOT FOUND'

# ---------------------------
# interactive confirmation helper
# ---------------------------
def confirm_name(candidate_name, prompt="Just to confirm, your name is '{name}', right? (yes / no)"):
    """
    Ask the user to confirm the extracted candidate_name.
    Returns True if user confirms, False otherwise.
    Keeps interaction simple and non-invasive.
    """
    if not candidate_name or candidate_name.strip() == "":
        print("I couldn't find a name in that input. Try again.")
        return False

    raw = input(prompt.format(name=candidate_name) + "\n> ").strip().lower()
    if raw in ["yes", "y"]:
        return True
    if raw in ["no", "n"]:
        return False

    # fallback: handle unexpected replies politely, ask once more
    raw = input("Please answer 'yes' or 'no'.\n> ").strip().lower()
    return raw in ["yes", "y"]

    

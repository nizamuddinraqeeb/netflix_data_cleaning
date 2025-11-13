import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sb 
import json
import re

data = pd.read_csv('raw_data.csv') 


#remove unwanted columns and rename some columns
data = data.rename(columns={ 'vote_average': 'rating', 'vote_count': 'votes'})
data = data.drop(columns=['homepage','budget','poster_path','original_language','overview','id','keywords','production_companies','production_countries','revenue','runtime','spoken_languages','status','tagline','original_title' ,'adult', 'backdrop_path', 'imdb_id'])


#fill missing values and convert all dates into datetime format
data.fillna({'title': 'unknown', 'release_date': '1900-01-01', 'genres': 'unknown'}, inplace=True)
data["release_date"] = pd.to_datetime(data["release_date"], errors="coerce")


#Standardize the title column
def normalize_title(title):
    if pd.isna(title):
        return title
    title = title.lower()                          # lowercase
    title = re.sub(r"[^\w\s]", "", title)          # remove punctuation
    title = re.sub(r"\s+", "-", title.strip())     # spaces → hyphens
    return title
data["title"] = data["title"].apply(normalize_title)


# Standardize the genres column
def normalize_genres(g):
    g = str(g).replace(" ", "").replace(",", "_")
    return g
data["genres"] = data["genres"].apply(normalize_genres)


#Remove duplicates and null values  
data.drop_duplicates(subset=["title", "release_date", "genres"], inplace=True) 
data.dropna(subset=["title"], inplace=True)
fake_nulls = ["", "NA", "NaN", "nan", "NULL", "null", "N/A", "n/a", "NaT"]
data = data[~data.isin(fake_nulls).any(axis=1)]

  
data.to_csv('cleaned_data.csv', index=False)

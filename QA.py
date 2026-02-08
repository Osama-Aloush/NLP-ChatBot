import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import pairwise_distances

from spell_check import text_preprocessing

# dataset path
data_path = './dataset/question_answering.csv'

def answer_Q(query, threshold):

    df = pd.read_csv(data_path)
    df['processed_Q'] = df['Question'].apply(text_preprocessing, type='stemming')
    df['processed_A'] = df['Answer'].apply(text_preprocessing, type='stemming')

    # TF-IDF on processed questions
    tfidf_vec = TfidfVectorizer(analyzer='word')
    transformed_vec = tfidf_vec.fit_transform(df['processed_Q'])

    # Process the query
    processed_query = text_preprocessing(query, 'stemming')
    input_tfidf = tfidf_vec.transform([processed_query])

    # Cosine similarity
    cos = 1 - pairwise_distances(transformed_vec, input_tfidf, metric='cosine')

    # Select best match
    max_score = cos.max()


    if max_score >= threshold:
        id = np.argmax(cos)
        return df['Answer'].iloc[id]
    else:
        if max_score < 0.45:
            return ("I'm not sure about that. You can ask me things like:\n"
                    "- General knowledge questions\n"
                    "- Definitions\n"
                    "- Topic explanations\n"
                    "Try rephrasing your question!")
        else:
            return 'NOT FOUND'


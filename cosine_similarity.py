# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer


def cosine_similarity(x, y):
    if len(x) != len(y):
        return None

    dot_product = np.dot(x, y)

    magnitude_x = np.sqrt(np.sum(x ** 2))
    magnitude_y = np.sqrt(np.sum(y ** 2))

    cosine_similarity = dot_product / (magnitude_x * magnitude_y)

    return cosine_similarity


corpus = ['data science is one of the most important fields of science', 'this is one of the best data science courses',
          'data scientists analyze test']

X = CountVectorizer().fit_transform(corpus).toarray()
print(X)
cos_sim_1_2 = cosine_similarity(X[0, :], X[1, :])
cos_sim_1_3 = cosine_similarity(X[0, :], X[2, :])
cos_sim_2_3 = cosine_similarity(X[1, :], X[2, :])

print('Cosine Similarity between: ')
print('\tDocument 1 and Document 2:', cos_sim_1_2)
print('\tDocument 1 and Document 3:', cos_sim_1_3)
print('\tDocument 2 and Document 3:', cos_sim_2_3)
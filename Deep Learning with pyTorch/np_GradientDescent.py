# Python 3.12.1

import numpy as np
import pandas as pd

true_b = 1
true_w = 2
N = 100
x = np.rand(100)
epsilon = (0.1 * np.randn(N, 1))

# Equation
y = true_b + true_w * x + epsilon

# bag of words, lemmatization, stemming, n-gram, stop-words, word2vec, tfidf (maths)
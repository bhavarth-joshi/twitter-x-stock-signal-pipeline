from sklearn.feature_extraction.text import HashingVectorizer, TfidfTransformer

hash_vec = HashingVectorizer(n_features=2**16, alternate_sign=False)
tfidf = TfidfTransformer()

def batch_tfidf(texts):
    Xh = hash_vec.transform(texts)
    X = tfidf.fit_transform(Xh)
    return X

import math


docs = [
    "apple banana apple",
    "banana orange banana",
    "apple orange banana"
]


docs = [d.split() for d in docs]


vocab = set(w for doc in docs for w in doc)

df = {}
for word in vocab:
    df[word] = sum(1 for doc in docs if word in doc)


N = len(docs)
idf = {}
for word in vocab:
    idf[word] = math.log(N / df[word])

tf = []
for doc in docs:
    d = {}
    for word in vocab:
        d[word] = doc.count(word) / len(doc)
    tf.append(d)

print("TF:", tf)
print("DF:", df)
print("IDF:", idf)
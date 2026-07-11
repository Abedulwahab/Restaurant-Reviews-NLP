import pandas as pd
from collections import Counter

def most_common_elements1(df, num=5):
    #from collections import Counter
    all_values = df.values.flatten()
    counter = Counter(all_values)
    most_common_elements = counter.most_common(num)
    print(most_common_elements)
    

def most_common_elements2(List, num=5):
    #from collections import Counter
    all_values = [item for sublist in List for item in sublist]
    counter = Counter(all_values)
    most_common_elements = counter.most_common(5)
    print(most_common_elements)





dataset=pd.read_csv('Restaurant_Reviews.tsv',delimiter='\t')

import re
import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
corpus=[]
for x in range(0,1000):
    review=re.sub('[^a-zA-Z]',' ',dataset['Review'][x])
    review=review.lower()
    review=review.split()
    ps=PorterStemmer()
    review=[ ps.stem(word) for word in review if not word in set(stopwords.words('english'))]
    review=' '.join(review)
    corpus.append(review)


for i in range(len(corpus)):
    corpus[i]=corpus[i].split()

df=pd.DataFrame(corpus)

most_common_elements1(df,5)
most_common_elements2(corpus,5)


"""
List = ["AA", "BB", "AA", "CC", "NN"]
List2 = ["GG", "AA", "BB", "HH", "NN"]
List3 = ["WW", "MM", "BB", "CC", "JJ"]

List4=[List,List2,List3]
D1 = dict(First=List, second=List2, therd=List3)

df = pd.DataFrame(D1)


most_common_elements1(df,5)
"""
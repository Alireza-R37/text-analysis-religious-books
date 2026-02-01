import pdfplumber
import nltk
import requests
from collections import Counter
nltk.download('stopwords')

r = requests.get('https://www.clearquran.com/downloads/quran-english-translation-clearquran-edition-allah.pdf')

with open("quran.pdf", "wb") as f:
    f.write(r.content)


text = ""

with pdfplumber.open("quran.pdf") as pdf:
    for page in pdf.pages:
        text += page.extract_text() + "\n"

print("TEXT LENGTH:", len(text))




tokenizer = nltk.tokenize.RegexpTokenizer('\w+')

tokens = tokenizer.tokenize(text)

words = [token.lower() for token in tokens]

# Print out the first eight words
#words[:8]

stop_words = nltk.corpus.stopwords.words('english')

# Print out the first eight stop words
#stop_words[:8]

words_no_stop = [word for word in words if word not in stop_words]

# Print the first five words_no_stop to check that stop words are gone
#words_no_stop[:5]

count = Counter(words_no_stop)

top_ten = count.most_common(10)

print(top_ten)


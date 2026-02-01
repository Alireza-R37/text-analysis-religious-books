from bs4 import BeautifulSoup
import nltk
import requests
from collections import Counter
nltk.download('stopwords')


r = requests.get('https://www.bcgreen.com/gutenberg/bible11a.html?utm_source=chatgpt.com')

r.encoding = 'utf-8'

html = r.text

#print(html[0:2000])

html_soup = BeautifulSoup(html, "html.parser")

moby_text = html_soup.get_text()




tokenizer = nltk.tokenize.RegexpTokenizer('\w+')

tokens = tokenizer.tokenize(moby_text)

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


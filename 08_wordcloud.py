# 8. Word cloud of one speech (higher frequency = bigger word)
# Needs: pip install wordcloud matplotlib
from nltk.probability import FreqDist
from nltk.corpus import inaugural, stopwords
from wordcloud import WordCloud
import matplotlib.pyplot as plt

stop = set(stopwords.words('english'))

words = [w.lower() for w in inaugural.words('2009-Obama.txt')
         if w.isalpha() and w.lower() not in stop]
fd = FreqDist(words)
print("Top 10:", fd.most_common(10))

wc = WordCloud(width=1000, height=500, background_color='white')
wc.generate_from_frequencies(dict(fd))
wc.to_file('wordcloud_obama_2009.png')

plt.figure(figsize=(12, 6))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.title('Obama 2009 Inaugural Address')
plt.show()

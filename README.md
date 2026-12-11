# NLTK Inaugural Address Analysis

Text analysis using NLTK on the Brown and Inaugural corpora.

## Files (run in order)

| File | What it does |
|------|--------------|
| `01_installation.py` | Checks NLTK version, downloads required data |
| `02_brown_corpus.py` | Brown corpus: categories, words, sentences, tagged words |
| `03_inaugural_comparison.py` | First 10 words of different presidents' speeches |
| `04_obama_top5.py` | Obama's top 5 words, first term vs second term |
| `05_conditional_freqdist.py` | Conditional frequency distributions |
| `06_high_sounding_words.py` | High-sounding (8+ letter) words in one speech |
| `07_high_sounding_percentage.py` | Percentage of a speech that is high-sounding |
| `08_wordcloud.py` | Word cloud of one speech |

## Setup

```
pip install -r requirements.txt
python 01_installation.py
python 02_brown_corpus.py
```

## Output

`08_wordcloud.py` saves `wordcloud_obama_2009.png` (bigger word = higher frequency).

## Tech

Python 3.11, NLTK, WordCloud, Matplotlib

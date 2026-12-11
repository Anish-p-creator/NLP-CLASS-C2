# 1. Installation check and data download
# Run in Command Prompt first: pip install -r requirements.txt
import nltk

print("NLTK version:", nltk.__version__)

for pkg in ['brown', 'inaugural', 'stopwords', 'punkt_tab']:
    nltk.download(pkg)

print("All data downloaded.")

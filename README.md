# Word Frequency & Text Explorer

An NLP-based text analytics tool that parses unstructured chat/text data 
and extracts linguistic insights — word frequency, lexical diversity, 
and category-wise usage patterns using Conditional Frequency Distribution.

## Features

- **Parsing**: Regex-based WhatsApp chat export parser (handles multi-line 
  messages, Android/iOS formats)
- **Cleaning & Tokenization**: Custom Hinglish + English stopword filtering, 
  emoji extraction, URL/junk message removal
- **Word Frequency Analysis**: Per-sender word frequency using `Counter`
- **Conditional Frequency Distribution**: Compare word usage patterns 
  across senders and time-of-day using NLTK's `ConditionalFreqDist`
- **Lexical Diversity**: Unique-word-to-total-word ratio per sender
- **Visualization**: Bar charts and word clouds via Matplotlib/WordCloud

## Tech Stack

Python, NLTK, Matplotlib, WordCloud, Regex

## Project Structure

\```
word-frequency-explorer/
├── src/
│   ├── parser.py       # Parses raw chat export into structured data
│   ├── cleaner.py      # Tokenization + stopword removal
│   ├── frequency.py    # Word frequency per sender
│   ├── cfd_analysis.py # Conditional Frequency Distribution
│   ├── diversity.py    # Lexical diversity metrics
│   └── visualize.py    # Charts and word clouds
├── data/                # (gitignored — place your own chat.txt here)
├── output/              # Generated charts (gitignored)
└── requirements.txt
\```

## How to Run

1. Export a WhatsApp chat (Without Media) and save it as `data/chat.txt`
2. Install dependencies:
   \```
   pip install -r requirements.txt
   \```
3. Run each stage:
   \```
   python src/parser.py
   python src/frequency.py
   python src/cfd_analysis.py
   python src/diversity.py
   python src/visualize.py
   \```

## Sample Output

*(Add 1-2 screenshots of your charts/wordclouds here once you're okay 
sharing non-sensitive ones — e.g. crop out any personal message content 
visible in wordclouds)*

## Future Scope

- Django-based web interface for file upload and interactive dashboard
- Sentiment analysis integration
- Support for other text sources (books, articles, PDFs)

## Author

Sagar Kumar Singh
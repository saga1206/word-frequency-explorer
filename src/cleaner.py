import re
import string
from collections import Counter

# Hardcoded stopwords — no internet download needed, works offline always.
# This is more reliable for production/deployment anyway.
ENGLISH_STOPWORDS = {
    'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you',
    'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his',
    'himself', 'she', 'her', 'hers', 'herself', 'it', 'its', 'itself',
    'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which',
    'who', 'whom', 'this', 'that', 'these', 'those', 'am', 'is', 'are',
    'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having',
    'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if',
    'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for',
    'with', 'about', 'against', 'between', 'into', 'through', 'during',
    'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down',
    'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further',
    'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how',
    'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other',
    'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so',
    'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don',
    'should', 'now', 'also', 'pm', 'am', 'yes', 'ok'
}

HINGLISH_STOPWORDS = {
    'sagar', 'singh', 'shreshth', 'rai','hai', 'hain', 'ka', 'ki', 'ke', 'ko', 'se', 'me', 'mein', 'aur',
    'ya', 'to', 'toh', 'bhi', 'nahi', 'nahin', 'kya', 'kyu', 'kyun',
    'h', 'hu', 'hun', 'tha', 'thi', 'the', 'ye', 'yeh', 'wo', 'woh',
    'na', 'ho', 'hoga', 'raha', 'rahi', 'rha', 'rhe', 'kar', 'karo',
    'bas', 'accha', 'acha', 'achha', 'okay', 'bro', 'bhai',
    'mujhe', 'mai', 'main', 'hi', 'ek', 'pe', 'tu', 'ni', 'abbe',
    'hmm', 'hmmm', 'agar', 'maine', 'tumhe', 'usne', 'unhe',
    'kuch', 'kuchh', 'sab', 'sabhi', 'iska', 'uska', 'apna', 'apni',
    'wala', 'wali', 'wale', 'thik', 'theek', 'jo', 'de', 'le', 'liye',
    'vo', 'nhi', 'hn', 'hua', 'fir', 'aa', 'ha', 'mat', 'tak'
}

WHATSAPP_ARTIFACTS = {'message', 'edited', 'deleted', 'omitted'}

ALL_STOPWORDS = ENGLISH_STOPWORDS | HINGLISH_STOPWORDS | WHATSAPP_ARTIFACTS

# Patterns to filter out non-content messages
JUNK_PATTERNS = [
    r'<media omitted>',
    r'this message was deleted',
    r'you deleted this message',
    r'missed voice call',
    r'missed video call',
]

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F680-\U0001F6FF"  # transport & map symbols
    "\U0001F1E0-\U0001F1FF"  # flags
    "\U00002700-\U000027BF"
    "\U0001F900-\U0001F9FF"
    "\U00002600-\U000026FF"
    "]+", flags=re.UNICODE
)

def is_junk_message(text):
    text_lower = text.lower()
    return any(re.search(pattern, text_lower) for pattern in JUNK_PATTERNS)

def extract_emojis(text):
    return EMOJI_PATTERN.findall(text)

def clean_and_tokenize(text):
    # Remove URLs first
    text = re.sub(r'http\S+|www\.\S+', '', text)

    # Remove emojis from text (we've already extracted them separately)
    text_no_emoji = EMOJI_PATTERN.sub('', text)
    
    # Lowercase + remove punctuation
    text_clean = text_no_emoji.lower().translate(
        str.maketrans('', '', string.punctuation)
    )
    
    # Tokenize (simple whitespace split works fine for chat data)
    tokens = text_clean.split()
    
    # Remove stopwords and single-character tokens
    tokens = [t for t in tokens if t not in ALL_STOPWORDS and len(t) > 1]
    
    return tokens

def process_messages(messages):
    """
    Takes the parsed messages (from Step 1) and returns cleaned data:
    - filters junk messages
    - adds 'tokens' and 'emojis' keys to each message dict
    """
    processed = []
    for msg in messages:
        if is_junk_message(msg['message']):
            continue
        
        emojis = extract_emojis(msg['message'])
        tokens = clean_and_tokenize(msg['message'])
        
        processed.append({
            **msg,
            'tokens': tokens,
            'emojis': emojis
        })
    
    return processed


# ---- Test it ----
if __name__ == '__main__':
    from parser import parse_whatsapp_chat  # Step 1 file
    
    chats = parse_whatsapp_chat('data/chat.txt')
    cleaned = process_messages(chats)
    
    print(f"Original messages: {len(chats)}")
    print(f"After removing junk: {len(cleaned)}")
    print("\nSample cleaned message:")
    print(cleaned[0])
    
    # Quick sanity check — total tokens across all messages
    all_tokens = [tok for msg in cleaned for tok in msg['tokens']]
    print(f"\nTotal meaningful tokens: {len(all_tokens)}")
    print(f"Top 10 raw word counts: {Counter(all_tokens).most_common(10)}")
from collections import Counter, defaultdict

def word_frequency_per_sender(processed_messages):
    """
    Returns a dict: {sender_name: Counter({word: count, ...})}
    """
    sender_word_counts = defaultdict(Counter)
    
    for msg in processed_messages:
        sender = msg['sender']
        sender_word_counts[sender].update(msg['tokens'])
    
    return sender_word_counts


def sender_stats(processed_messages):
    """
    Returns overall stats per sender:
    - total messages sent
    - total words used
    - top 10 most common words
    - average words per message
    """
    stats = defaultdict(lambda: {'messages': 0, 'total_words': 0})
    word_counts = word_frequency_per_sender(processed_messages)
    
    for msg in processed_messages:
        sender = msg['sender']
        stats[sender]['messages'] += 1
        stats[sender]['total_words'] += len(msg['tokens'])
    
    result = {}
    for sender, data in stats.items():
        avg_words = round(data['total_words'] / data['messages'], 2) if data['messages'] else 0
        result[sender] = {
            'total_messages': data['messages'],
            'total_words_used': data['total_words'],
            'avg_words_per_message': avg_words,
            'top_10_words': word_counts[sender].most_common(10)
        }
    
    return result


# ---- Test it ----
if __name__ == '__main__':
    from parser import parse_whatsapp_chat
    from cleaner import process_messages
    
    chats = parse_whatsapp_chat('data/chat.txt')
    cleaned = process_messages(chats)
    
    stats = sender_stats(cleaned)
    
    for sender, data in stats.items():
        print(f"\n{'='*50}")
        print(f"Sender: {sender}")
        print(f"Total messages: {data['total_messages']}")
        print(f"Total words used: {data['total_words_used']}")
        print(f"Avg words/message: {data['avg_words_per_message']}")
        print(f"Top 10 words: {data['top_10_words']}")
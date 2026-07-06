def lexical_diversity(tokens):
    """
    Returns unique_words / total_words ratio.
    Higher value = more varied vocabulary
    """
    if len(tokens) == 0:
        return 0
    return round(len(set(tokens)) / len(tokens), 4)


def lexical_diversity_per_sender(processed_messages):
    from collections import defaultdict
    
    sender_tokens = defaultdict(list)
    for msg in processed_messages:
        sender_tokens[msg['sender']].extend(msg['tokens'])
    
    results = {}
    for sender, tokens in sender_tokens.items():
        results[sender] = {
            'total_words': len(tokens),
            'unique_words': len(set(tokens)),
            'lexical_diversity': lexical_diversity(tokens)
        }
    return results


if __name__ == '__main__':
    from parser import parse_whatsapp_chat
    from cleaner import process_messages
    
    chats = parse_whatsapp_chat('data/chat.txt')
    cleaned = process_messages(chats)
    
    diversity = lexical_diversity_per_sender(cleaned)
    for sender, data in diversity.items():
        print(f"\n{sender}:")
        print(f"  Total words: {data['total_words']}")
        print(f"  Unique words: {data['unique_words']}")
        print(f"  Lexical diversity: {data['lexical_diversity']}")
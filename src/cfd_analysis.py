from nltk import ConditionalFreqDist

def build_cfd_by_sender(processed_messages):
    """
    Condition = sender, Event = word
    This lets us compare word usage patterns across people using NLTK's
    built-in ConditionalFreqDist structure (proper NLP approach).
    """
    pairs = []
    for msg in processed_messages:
        sender = msg['sender']
        for word in msg['tokens']:
            pairs.append((sender, word))
    
    cfd = ConditionalFreqDist(pairs)
    return cfd


def build_cfd_by_hour(processed_messages):
    """
    Condition = hour of day, Event = word
    Useful to see: what words/topics dominate morning vs night chats
    """
    pairs = []
    for msg in processed_messages:
        # Extract hour from time string, e.g. "1:51 PM" -> normalize to 24hr
        try:
            time_str = msg['time'].replace('\u202f', ' ').strip()  # handle narrow no-break space
            hour = int(time_str.split(':')[0])
            period = time_str.split()[-1].lower()
            if period == 'pm' and hour != 12:
                hour += 12
            elif period == 'am' and hour == 12:
                hour = 0
        except (ValueError, IndexError):
            continue
        
        for word in msg['tokens']:
            pairs.append((hour, word))
    
    cfd = ConditionalFreqDist(pairs)
    return cfd


# ---- Test it ----
if __name__ == '__main__':
    from parser import parse_whatsapp_chat
    from cleaner import process_messages
    
    chats = parse_whatsapp_chat('data/chat.txt')
    cleaned = process_messages(chats)
    
    print("=== CFD by Sender ===")
    cfd_sender = build_cfd_by_sender(cleaned)
    for sender in cfd_sender.conditions():
        print(f"\n{sender} — top 5 words:")
        print(cfd_sender[sender].most_common(5))
    
    print("\n\n=== CFD by Hour of Day ===")
    cfd_hour = build_cfd_by_hour(cleaned)
    for hour in sorted(cfd_hour.conditions()):
        print(f"\nHour {hour}:00 — top 3 words:")
        print(cfd_hour[hour].most_common(3))
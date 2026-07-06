import re
from collections import Counter, defaultdict

def parse_whatsapp_chat(filepath):
    # Pattern matches: date, time - sender: message
    pattern = r'^(\d{1,2}/\d{1,2}/\d{2,4}),\s(\d{1,2}:\d{2}\s?[ap]m)\s-\s(.*?):\s(.*)$'
    
    messages = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            match = re.match(pattern, line, re.IGNORECASE)
            if match:
                date, time, sender, text = match.groups()
                messages.append({
                    'date': date,
                    'time': time,
                    'sender': sender.strip(),
                    'message': text.strip()
                })
            elif messages:
                # multi-line message (continuation) — append to last message
                messages[-1]['message'] += ' ' + line
    
    return messages

# Test it
chats = parse_whatsapp_chat('data/chat.txt')
print(f"Total messages parsed: {len(chats)}")
print(chats[0])  # check first entry
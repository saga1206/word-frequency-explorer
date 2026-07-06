import matplotlib.pyplot as plt
from wordcloud import WordCloud

def plot_top_words(word_counter, sender_name, top_n=10, save_path=None):
    top_words = word_counter.most_common(top_n)
    words, counts = zip(*top_words)
    
    plt.figure(figsize=(10, 6))
    plt.barh(words[::-1], counts[::-1], color='#4C72B0')
    plt.xlabel('Frequency')
    plt.title(f'Top {top_n} Words — {sender_name}')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path)
        print(f"Saved: {save_path}")
    plt.show()


def generate_wordcloud(word_counter, sender_name, save_path=None):
    wc = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_counter)
    
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.title(f'Word Cloud — {sender_name}')
    
    if save_path:
        plt.savefig(save_path)
        print(f"Saved: {save_path}")
    plt.show()


def plot_lexical_diversity_comparison(diversity_dict, save_path=None):
    senders = list(diversity_dict.keys())
    scores = [diversity_dict[s]['lexical_diversity'] for s in senders]
    
    plt.figure(figsize=(8, 5))
    plt.bar(senders, scores, color='#55A868')
    plt.ylabel('Lexical Diversity (unique/total)')
    plt.title('Lexical Diversity Comparison')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path)
        print(f"Saved: {save_path}")
    plt.show()


if __name__ == '__main__':
    from parser import parse_whatsapp_chat
    from cleaner import process_messages
    from frequency import word_frequency_per_sender
    from diversity import lexical_diversity_per_sender
    
    chats = parse_whatsapp_chat('data/chat.txt')
    cleaned = process_messages(chats)
    
    word_counts = word_frequency_per_sender(cleaned)
    diversity = lexical_diversity_per_sender(cleaned)
    
    # Create an 'output' folder for saved charts
    import os
    os.makedirs('output', exist_ok=True)
    
    for sender, counter in word_counts.items():
        safe_name = sender.replace(' ', '_')
        plot_top_words(counter, sender, save_path=f'output/top_words_{safe_name}.png')
        generate_wordcloud(counter, sender, save_path=f'output/wordcloud_{safe_name}.png')
    
    plot_lexical_diversity_comparison(diversity, save_path='output/lexical_diversity_comparison.png')
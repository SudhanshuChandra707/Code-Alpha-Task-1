import re
import math
from collections import Counter

# ---------------------------------------
# FAQ CHATBOT USING NLP
# TF-IDF + COSINE SIMILARITY
# ---------------------------------------

faqs = [
    {
        "question": "What are your working hours?",
        "answer": "Our working hours are 9 AM to 6 PM, Monday to Saturday."
    },
    {
        "question": "How can I contact customer support?",
        "answer": "You can contact customer support through email or our helpline."
    },
    {
        "question": "What payment methods are accepted?",
        "answer": "We accept UPI, debit cards, credit cards and net banking."
    },
    {
        "question": "How can I track my order?",
        "answer": "You can track your order using the tracking ID provided after purchase."
    },
    {
        "question": "What is your return policy?",
        "answer": "You can return a product within 7 days of delivery."
    },
    {
        "question": "How can I cancel my order?",
        "answer": "You can cancel your order before it is shipped."
    },
    {
        "question": "How long does delivery take?",
        "answer": "Normally, delivery takes 3 to 5 business days."
    },
    {
        "question": "Do you provide refunds?",
        "answer": "Yes, refunds are processed within 5 to 7 business days."
    },
    {
        "question": "Is cash on delivery available?",
        "answer": "Yes, cash on delivery is available in selected locations."
    },
    {
        "question": "How can I create an account?",
        "answer": "Click on the Sign Up button and enter your name, email and password."
    }
]

# Common words removed during preprocessing
stop_words = {
    "is", "am", "are", "the", "a", "an", "of",
    "to", "in", "on", "for", "and", "or", "do",
    "does", "can", "i", "you", "your", "my",
    "me", "how", "what", "when", "where", "who",
    "it", "this", "that", "with", "be", "will",
    "we", "our", "have", "has", "please"
}

# Text preprocessing: lowercase, tokenization, stopword removal
def preprocess(text):
    text = text.lower()
    words = re.findall(r'[a-z0-9]+', text)
    words = [word for word in words if word not in stop_words]
    return words


# Prepare FAQ documents
documents = [
    preprocess(faq["question"]) for faq in faqs
]


# Calculate IDF (Inverse Document Frequency)
def calculate_idf(documents):
    idf = {}
    total_docs = len(documents)

    all_words = set(word for doc in documents for word in doc)

    for word in all_words:
        count = sum(1 for doc in documents if word in doc)
        idf[word] = math.log((1 + total_docs) / (1 + count)) + 1

    return idf


idf = calculate_idf(documents)


# Convert text into TF-IDF vector
def tfidf_vector(words):
    frequency = Counter(words)
    total = len(words)

    vector = {}

    if total == 0:
        return vector

    for word, count in frequency.items():
        tf = count / total
        vector[word] = tf * idf.get(word, 0)

    return vector


# Calculate Cosine Similarity
def cosine_similarity(vec1, vec2):
    common_words = set(vec1) & set(vec2)

    dot_product = sum(vec1[word] * vec2[word] for word in common_words)

    magnitude1 = math.sqrt(sum(value * value for value in vec1.values()))
    magnitude2 = math.sqrt(sum(value * value for value in vec2.values()))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (magnitude1 * magnitude2)


# Precalculate FAQ vectors
faq_vectors = [
    tfidf_vector(document) for document in documents
]


# Find the best matching FAQ
def get_answer(user_question):
    words = preprocess(user_question)

    if not words:
        return None, 0

    query_vector = tfidf_vector(words)

    best_score = 0
    best_index = -1

    for index, faq_vector in enumerate(faq_vectors):
        score = cosine_similarity(query_vector, faq_vector)

        if score > best_score:
            best_score = score
            best_index = index

    # Minimum similarity threshold
    if best_index == -1 or best_score < 0.15:
        return None, best_score

    return faqs[best_index]["answer"], best_score


# Chatbot interface
def chatbot():
    print("\n" + "=" * 45)
    print("          WELCOME TO FAQ CHATBOT")
    print("=" * 45)
    print("Ask me anything about online shopping!")
    print("Type 'exit' to close the chatbot.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("\nBot: Thank you for using our FAQ chatbot!")
            print("Have a nice day!")
            break

        answer, score = get_answer(user_input)

        if answer:
            print("\nBot:", answer)
            print("Match Confidence: {:.2f}%".format(score * 100))
        else:
            print("\nBot: Sorry, I couldn't understand your question.")
            print("Please try asking in a different way.")


# Run the chatbot
if __name__ == "__main__":
    chatbot()

"""
Test Queries for Customer Support Agent
Contains example queries for testing different scenarios
"""

# Test queries organized by category and sentiment
TEST_QUERIES = {
    "technical": {
        "negative": [
            "My internet connection keeps dropping. This is very frustrating!",
            "The app crashes every time I try to upload a file. This is unacceptable!",
            "I can't log into my account and I'm locked out. This is terrible!",
            "The website is not loading properly and I'm losing business!",
            "Your software is completely broken and I want a refund immediately!"
        ],
        "neutral": [
            "How do I reset my password?",
            "I need help setting up my account",
            "How do I update my profile information?",
            "Can you explain how to use the API?",
            "What are the system requirements for your software?"
        ],
        "positive": [
            "I love the new update! Great work on the interface improvements.",
            "The new feature is amazing! Thank you for listening to user feedback.",
            "Your technical support has been excellent. Keep up the great work!"
        ]
    },
    "billing": {
        "negative": [
            "I was charged twice for my subscription and I'm very angry!",
            "I haven't received my invoice yet and this is unprofessional!",
            "My subscription was renewed but I didn't authorize it. This is fraud!",
            "You charged me incorrectly and I want my money back now!",
            "I canceled my subscription but you're still charging me. This is illegal!"
        ],
        "neutral": [
            "Where can I find my receipt?",
            "What payment methods do you accept?",
            "Can I get a refund for my last purchase?",
            "How do I update my payment information?",
            "What is the billing cycle for my subscriptload_dotenv()
            groq_api_key = os.getenv("GROQ_API_KEY")ion?"
        ],
        "positive": [
            "Thank you for the quick refund processing!",
            "I appreciate the transparent billing system you have.",
            "The payment process was smooth and easy. Great job!"
        ]
    },
    "general": {
        "negative": [
            "I'm very disappointed with your service overall.",
            "This is the worst customer service I've ever experienced!",
            "I'm extremely frustrated and considering switching to a competitor.",
            "Your company has terrible communication and I'm done with you!",
            "I've had nothing but problems and I want to cancel everything!"
        ],
        "neutral": [
            "What are your business hours?",
            "Do you offer student discounts?",
            "How do I contact customer service?",
            "What is your return policy?",
            "Where is your company located?"
        ],
        "positive": [
            "Thank you for the excellent service!",
            "I love your new feature update!",
            "Your customer support team is fantastic!",
            "I'm very happy with your product and service!",
            "Keep up the amazing work! You're doing great!"
        ]
    }
}


def get_all_test_queries():
    """Get all test queries as a flat list."""
    all_queries = []
    for category, sentiments in TEST_QUERIES.items():
        for sentiment, queries in sentiments.items():
            for query in queries:
                all_queries.append({
                    "query": query,
                    "expected_category": category.capitalize(),
                    "expected_sentiment": sentiment.capitalize()
                })
    return all_queries


def get_queries_by_category(category: str):
    """Get all queries for a specific category."""
    category_lower = category.lower()
    if category_lower not in TEST_QUERIES:
        return []

    queries = []
    for sentiment, query_list in TEST_QUERIES[category_lower].items():
        for query in query_list:
            queries.append({
                "query": query,
                "expected_category": category.capitalize(),
                "expected_sentiment": sentiment.capitalize()
            })
    return queries


def get_queries_by_sentiment(sentiment: str):
    """Get all queries for a specific sentiment."""
    sentiment_lower = sentiment.lower()
    queries = []
    for category, sentiments in TEST_QUERIES.items():
        if sentiment_lower in sentiments:
            for query in sentiments[sentiment_lower]:
                queries.append({
                    "query": query,
                    "expected_category": category.capitalize(),
                    "expected_sentiment": sentiment.capitalize()
                })
    return queries


if __name__ == "__main__":
    print("=" * 60)
    print("Customer Support Agent - Test Queries")
    print("=" * 60)

    print(f"\nTotal test queries: {len(get_all_test_queries())}")

    print("\n" + "-" * 60)
    print("Queries by Category:")
    print("-" * 60)
    for category in ["technical", "billing", "general"]:
        queries = get_queries_by_category(category)
        print(f"\n{category.upper()}: {len(queries)} queries")
        for i, q in enumerate(queries[:2], 1):  # Show first 2
            print(f"  {i}. {q['query'][:60]}...")

    print("\n" + "-" * 60)
    print("Queries by Sentiment:")
    print("-" * 60)
    for sentiment in ["negative", "neutral", "positive"]:
        queries = get_queries_by_sentiment(sentiment)
        print(f"\n{sentiment.upper()}: {len(queries)} queries")
        for i, q in enumerate(queries[:2], 1):  # Show first 2
            print(f"  {i}. {q['query'][:60]}...")

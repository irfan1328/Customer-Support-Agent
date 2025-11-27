"""
Customer Support Agent - Streamlit UI
Simple web interface for testing the LangGraph customer support agent
"""

from customer_support_agent import run_customer_support, load_dataset
import streamlit as st
import json
import os
from pathlib import Path
from typing import Dict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import the customer support agent

# Page configuration
st.set_page_config(
    page_title="Customer Support Agent",
    page_icon="💬",
    layout="wide"
)

# Title and description
st.title("🤖 Intelligent Customer Support Agent")
st.markdown("""
This agent uses LangGraph to categorize queries, analyze sentiment, and provide appropriate responses.
""")

# Sidebar for dataset information
with st.sidebar:
    st.header("📊 Dataset Information")

    # Load and display dataset stats
    try:
        dataset = load_dataset()
        st.success(f"✅ Dataset loaded: {len(dataset)} queries")

        # Category distribution
        categories = {}
        sentiments = {}
        for item in dataset:
            cat = item.get('category', 'Unknown')
            sent = item.get('sentiment', 'Unknown')
            categories[cat] = categories.get(cat, 0) + 1
            sentiments[sent] = sentiments.get(sent, 0) + 1

        st.subheader("Category Distribution")
        for cat, count in categories.items():
            st.write(f"- **{cat}**: {count}")

        st.subheader("Sentiment Distribution")
        for sent, count in sentiments.items():
            st.write(f"- **{sent}**: {count}")

    except Exception as e:
        st.error(f"Error loading dataset: {str(e)}")

    st.markdown("---")
    st.markdown("### 🧪 Quick Test Queries")
    st.markdown("Try these example queries:")

    example_queries = [
        "My internet connection keeps dropping",
        "Where can I find my receipt?",
        "What are your business hours?",
        "I was charged twice for my subscription"
    ]

    for query in example_queries:
        if st.button(f"📝 {query[:40]}...", key=f"example_{query[:10]}"):
            st.session_state['query_input'] = query

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.header("💬 Enter Your Query")

    # Text input for query
    query_input = st.text_area(
        "Customer Query",
        height=150,
        placeholder="Enter your customer support query here...",
        key='query_input',
        value=st.session_state.get('query_input', '')
    )

    # Submit button
    if st.button("🚀 Process Query", type="primary", use_container_width=True):
        if query_input.strip():
            with st.spinner("Processing your query..."):
                try:
                    result = run_customer_support(query_input)
                    st.session_state['last_result'] = result
                    st.session_state['last_query'] = query_input
                except Exception as e:
                    st.error(f"Error processing query: {str(e)}")
        else:
            st.warning("Please enter a query first!")

with col2:
    st.header("📋 Results")

    if 'last_result' in st.session_state:
        result = st.session_state['last_result']
        query = st.session_state.get('last_query', '')

        # Display query
        st.subheader("Query")
        st.info(query)

        # Display category
        st.subheader("Category")
        category = result.get('category', 'Unknown')
        if 'Technical' in category:
            st.success(f"🔧 {category}")
        elif 'Billing' in category:
            st.warning(f"💳 {category}")
        else:
            st.info(f"📋 {category}")

        # Display sentiment
        st.subheader("Sentiment")
        sentiment = result.get('sentiment', 'Unknown')
        if 'Positive' in sentiment:
            st.success(f"😊 {sentiment}")
        elif 'Negative' in sentiment:
            st.error(f"😞 {sentiment}")
        else:
            st.info(f"😐 {sentiment}")

        # Display response
        st.subheader("Response")
        response = result.get('response', 'No response generated')
        st.text_area("Agent Response", response, height=200, disabled=True)

        # Action taken
        if 'escalated' in response.lower() or 'escalate' in response.lower():
            st.warning("⚠️ This query has been escalated to a human agent")
        else:
            st.success("✅ Query handled by AI agent")
    else:
        st.info("👆 Enter a query and click 'Process Query' to see results here")

# Dataset testing section
st.markdown("---")
st.header("🧪 Batch Testing with Dataset")

if st.button("Run Tests on Dataset", use_container_width=True):
    try:
        dataset = load_dataset()
        st.subheader(f"Testing {len(dataset)} queries from dataset...")

        results = []
        progress_bar = st.progress(0)

        for i, item in enumerate(dataset):
            query = item.get('query', '')
            if query:
                try:
                    result = run_customer_support(query)
                    results.append({
                        'query': query,
                        'predicted_category': result.get('category', ''),
                        'actual_category': item.get('category', ''),
                        'predicted_sentiment': result.get('sentiment', ''),
                        'actual_sentiment': item.get('sentiment', ''),
                        'response': result.get('response', '')
                    })
                except Exception as e:
                    st.warning(f"Error processing query {i+1}: {str(e)}")

            progress_bar.progress((i + 1) / len(dataset))

        # Display results
        st.success(f"✅ Processed {len(results)} queries")

        # Calculate accuracy
        category_correct = sum(1 for r in results if r['actual_category'].lower(
        ) in r['predicted_category'].lower())
        sentiment_correct = sum(1 for r in results if r['actual_sentiment'].lower(
        ) in r['predicted_sentiment'].lower())

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Category Accuracy", f"{category_correct}/{len(results)}",
                      f"{(category_correct/len(results)*100):.1f}%")
        with col2:
            st.metric("Sentiment Accuracy", f"{sentiment_correct}/{len(results)}",
                      f"{(sentiment_correct/len(results)*100):.1f}%")

        # Display detailed results
        with st.expander("View Detailed Results"):
            for i, result in enumerate(results):
                st.markdown(f"### Query {i+1}")
                st.write(f"**Query:** {result['query']}")
                st.write(
                    f"**Category:** Predicted: {result['predicted_category']} | Actual: {result['actual_category']}")
                st.write(
                    f"**Sentiment:** Predicted: {result['predicted_sentiment']} | Actual: {result['actual_sentiment']}")
                st.write(f"**Response:** {result['response'][:200]}...")
                st.markdown("---")

    except Exception as e:
        st.error(f"Error running batch tests: {str(e)}")

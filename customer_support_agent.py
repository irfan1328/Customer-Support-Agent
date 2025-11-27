"""
Customer Support Agent Module
Main module containing the LangGraph workflow and helper functions
"""

import json
from typing import Dict, TypedDict, List
from pathlib import Path
from langgraph.graph import StateGraph, END
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

# Optional: ensure Groq key exists
if not groq_api_key:
    raise ValueError("GROQ_API_KEY is missing from .env file")

# Define State Structure


class State(TypedDict):
    query: str
    category: str
    sentiment: str
    response: str


# -------------------------------------------------------
# Helper function to create Groq LLM
# -------------------------------------------------------
def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",   # or llama3-70b-8192
        temperature=0
    )


# -------------------------------------------------------
# Node Functions
# -------------------------------------------------------
def categorize(state: State) -> State:
    """Categorize the customer query into Technical, Billing, or General."""
    prompt = ChatPromptTemplate.from_template(
        "Categorize the following customer query into one of these categories: "
        "Technical, Billing, General. Respond with only the category name. Query: {query}"
    )
    chain = prompt | get_llm()
    category = chain.invoke({"query": state["query"]}).content.strip()
    return {"category": category}


def analyze_sentiment(state: State) -> State:
    """Analyze the sentiment of the customer query as Positive, Neutral, or Negative."""
    prompt = ChatPromptTemplate.from_template(
        "Analyze the sentiment of the following customer query. "
        "Respond with only one word: either 'Positive', 'Neutral', or 'Negative'. Query: {query}"
    )
    chain = prompt | get_llm()
    sentiment = chain.invoke({"query": state["query"]}).content.strip()
    return {"sentiment": sentiment}


def handle_technical(state: State) -> State:
    """Provide a technical support response to the query."""
    prompt = ChatPromptTemplate.from_template(
        "Provide a helpful and professional technical support response to the following query: {query}"
    )
    chain = prompt | get_llm()
    response = chain.invoke({"query": state["query"]}).content
    return {"response": response}


def handle_billing(state: State) -> State:
    """Provide a billing support response to the query."""
    prompt = ChatPromptTemplate.from_template(
        "Provide a helpful and professional billing support response to the following query: {query}"
    )
    chain = prompt | get_llm()
    response = chain.invoke({"query": state["query"]}).content
    return {"response": response}


def handle_general(state: State) -> State:
    """Provide a general support response to the query."""
    prompt = ChatPromptTemplate.from_template(
        "Provide a helpful and professional general support response to the following query: {query}"
    )
    chain = prompt | get_llm()
    response = chain.invoke({"query": state["query"]}).content
    return {"response": response}


def escalate(state: State) -> State:
    """Escalate the query to a human agent due to negative sentiment."""
    return {
        "response": "This query has been escalated to a human agent due to negative sentiment. A support representative will contact you shortly."
    }


# -------------------------------------------------------
# Routing Logic
# -------------------------------------------------------
def route_query(state: State) -> str:
    sentiment = state.get("sentiment", "").lower()
    category = state.get("category", "").lower()

    if "negative" in sentiment:
        return "escalate"
    elif "technical" in category:
        return "handle_technical"
    elif "billing" in category:
        return "handle_billing"
    else:
        return "handle_general"


# -------------------------------------------------------
# Graph Definition
# -------------------------------------------------------
workflow = StateGraph(State)

workflow.add_node("categorize", categorize)
workflow.add_node("analyze_sentiment", analyze_sentiment)
workflow.add_node("handle_technical", handle_technical)
workflow.add_node("handle_billing", handle_billing)
workflow.add_node("handle_general", handle_general)
workflow.add_node("escalate", escalate)

workflow.add_edge("categorize", "analyze_sentiment")

workflow.add_conditional_edges(
    "analyze_sentiment",
    route_query,
    {
        "handle_technical": "handle_technical",
        "handle_billing": "handle_billing",
        "handle_general": "handle_general",
        "escalate": "escalate"
    }
)

workflow.add_edge("handle_technical", END)
workflow.add_edge("handle_billing", END)
workflow.add_edge("handle_general", END)
workflow.add_edge("escalate", END)

workflow.set_entry_point("categorize")

app = workflow.compile()


# -------------------------------------------------------
# API Function
# -------------------------------------------------------
def run_customer_support(query: str) -> Dict[str, str]:
    results = app.invoke({"query": query})
    return {
        "category": results.get("category", "Unknown"),
        "sentiment": results.get("sentiment", "Unknown"),
        "response": results.get("response", "No response generated")
    }


# -------------------------------------------------------
# Dataset Loader
# -------------------------------------------------------
def load_dataset(file_path: str = "data/customer_support_dataset.json") -> List[Dict]:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Dataset file not found: {file_path}")
        return []
    except json.JSONDecodeError:
        print(f"Error decoding JSON from: {file_path}")
        return []


# -------------------------------------------------------
# Manual Test
# -------------------------------------------------------
if __name__ == "__main__":
    test_queries = [
        "My internet connection keeps dropping. Can you help?",
        "Where can I find my receipt?",
        "What are your business hours?"
    ]

    for query in test_queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        result = run_customer_support(query)
        print(f"Category: {result['category']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Response: {result['response']}")

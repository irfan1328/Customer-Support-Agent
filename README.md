# 🤖 Intelligent Customer Support Agent with LangGraph

A sophisticated customer support agent built using LangGraph that automatically categorizes customer queries, analyzes sentiment, and provides appropriate responses or escalates issues to human agents.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Dataset](#dataset)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Configuration](#configuration)

## 🎯 Overview

This project demonstrates how to build an intelligent customer support system using LangGraph, a powerful framework for creating complex language model workflows. The agent processes customer queries through a multi-step pipeline:

1. **Query Categorization**: Classifies queries into Technical, Billing, or General categories
2. **Sentiment Analysis**: Determines if the query is Positive, Neutral, or Negative
3. **Smart Routing**: Routes queries to appropriate handlers based on category and sentiment
4. **Response Generation**: Generates contextually appropriate responses
5. **Escalation**: Automatically escalates negative sentiment queries to human agents

## ✨ Features

- **Intelligent Categorization**: Automatically categorizes customer queries
- **Sentiment Analysis**: Detects customer sentiment to prioritize urgent issues
- **Context-Aware Responses**: Generates appropriate responses based on query type
- **Automatic Escalation**: Escalates negative sentiment queries to human agents
- **Web UI**: Simple Streamlit interface for easy testing
- **Dataset Integration**: Uses JSON dataset for testing and evaluation
- **Batch Testing**: Test multiple queries at once with accuracy metrics

## 🏗️ Architecture

The system uses a graph-based workflow (LangGraph) with the following nodes:

```
┌─────────────┐
│   Query     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Categorize  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Sentiment  │
└──────┬──────┘
       │
       ├─── Negative ──► Escalate
       │
       ├─── Technical ──► Handle Technical
       │
       ├─── Billing ──► Handle Billing
       │
       └─── General ──► Handle General
```

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Steps

1. **Clone or download the project**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**:
   - Create a `.env` file in the project root
   - Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## 💻 Usage

### Option 1: Web UI (Recommended for Testing)

Run the Streamlit application:

```bash
streamlit run app.py
```

This will open a web interface in your browser where you can:
- Enter customer queries
- View categorization and sentiment analysis
- See generated responses
- Run batch tests on the dataset

### Option 2: Python Script

Run the main agent module:

```bash
python customer_support_agent.py
```

### Option 3: Jupyter Notebook

Open and run `customer_support_agent_langgraph.ipynb` in Jupyter:

```bash
jupyter notebook customer_support_agent_langgraph.ipynb
```

### Option 4: Test Queries

Run the test queries file:

```bash
python test_queries.py
```

## 📊 Dataset

The project includes a JSON dataset (`data/customer_support_dataset.json`) with 20 sample customer queries covering:

- **Categories**: Technical, Billing, General
- **Sentiments**: Positive, Neutral, Negative

### Dataset Format

```json
[
  {
    "id": 1,
    "query": "My internet connection keeps dropping. Can you help?",
    "category": "Technical",
    "sentiment": "Negative"
  },
  ...
]
```

### Using Twitter Datasets

The project includes a script to convert Twitter customer support datasets to our JSON format:

#### 1. Download Twitter Dataset

**Recommended Sources:**
- **Kaggle**: [Customer Support on Twitter](https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter)
  - Over 3 million tweets and replies from major brands
  - Free to download (requires Kaggle account)
- **Papers with Code**: [Customer Support on Twitter](https://paperswithcode.com/dataset/customer-support-on-twitter)
- **Hugging Face**: Search for "customer support twitter" datasets

#### 2. Convert Twitter CSV to JSON

Use the conversion script:

```bash
# Basic usage
python convert_twitter_dataset.py path/to/twitter_data.csv

# Specify output path and max rows
python convert_twitter_dataset.py path/to/twitter_data.csv data/twitter_dataset.json 1000
```

The script will:
- Clean tweet text (remove URLs, mentions, hashtags)
- Automatically infer categories (Technical/Billing/General)
- Automatically infer sentiment (Positive/Neutral/Negative)
- Save to JSON format compatible with the agent

**Example:**
```bash
# Download dataset from Kaggle, then:
python convert_twitter_dataset.py ~/Downloads/twitter_support.csv data/twitter_dataset.json 2000
```

#### 3. Use the Converted Dataset

After conversion, update the dataset path in your code:

```python
from customer_support_agent import load_dataset

# Load Twitter dataset
dataset = load_dataset("data/twitter_dataset.json")
```

### Adding Your Own Dataset

**Option 1: Manual JSON Creation**
1. Create a JSON file in the `data/` directory
2. Follow the format shown above
3. Update the file path in `customer_support_agent.py` if needed

**Option 2: Convert from CSV**
1. Use `convert_twitter_dataset.py` to convert any CSV file
2. Ensure your CSV has a text column (script will auto-detect)
3. The script will automatically categorize and analyze sentiment

## 🧪 Testing

### Individual Query Testing

Use the web UI or run:

```python
from customer_support_agent import run_customer_support

result = run_customer_support("My internet connection keeps dropping")
print(result)
```

### Batch Testing

The web UI includes a batch testing feature that:
- Processes all queries from the dataset
- Calculates category and sentiment accuracy
- Displays detailed results

### Test Queries Module

The `test_queries.py` file contains organized test queries:

```python
from test_queries import get_all_test_queries, get_queries_by_category

# Get all test queries
all_queries = get_all_test_queries()

# Get queries by category
technical_queries = get_queries_by_category("technical")
```

## 📁 Project Structure

```
.
├── customer_support_agent_langgraph.ipynb  # Jupyter notebook version
├── customer_support_agent.py               # Main agent module
├── app.py                                  # Streamlit web UI
├── test_queries.py                         # Test queries collection
├── convert_twitter_dataset.py              # Twitter dataset converter
├── requirements.txt                        # Python dependencies
├── README.md                               # This file
├── DATASET_GUIDE.md                        # Detailed dataset guide
├── PRESENTATION.md                         # Project presentation
├── QUICKSTART.md                          # Quick start guide
├── .env                                    # Environment variables (create this)
└── data/
    └── customer_support_dataset.json       # Sample dataset
```

## 📦 Requirements

- `langgraph`: Graph-based workflow framework
- `langchain-core`: Core LangChain functionality
- `langchain-openai`: OpenAI integration
- `streamlit`: Web UI framework
- `python-dotenv`: Environment variable management
- `openai`: OpenAI API client

See `requirements.txt` for specific versions.

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with:

```
OPENAI_API_KEY=your_openai_api_key_here
```

### Customization

You can customize the agent by modifying:

- **Prompts**: Edit the prompt templates in `customer_support_agent.py`
- **Categories**: Update the categorization prompt to include new categories
- **Routing Logic**: Modify the `route_query` function
- **Response Style**: Adjust the response generation prompts

## 🎓 Use Cases

- Customer support automation
- Helpdesk ticket routing
- Sentiment monitoring
- Query classification
- Educational projects on LangGraph
- NLP workflow demonstrations

## 🔧 Troubleshooting

### Common Issues

1. **OpenAI API Key Error**
   - Ensure your `.env` file exists and contains a valid API key
   - Check that `python-dotenv` is installed

2. **Module Not Found**
   - Run `pip install -r requirements.txt`
   - Ensure you're in the correct directory

3. **Streamlit Not Starting**
   - Check that Streamlit is installed: `pip install streamlit`
   - Try: `python -m streamlit run app.py`

## 📚 Additional Resources

- **[DATASET_GUIDE.md](DATASET_GUIDE.md)**: Comprehensive guide on using Twitter datasets and other data sources
- **[PRESENTATION.md](PRESENTATION.md)**: Project presentation slides
- **[QUICKSTART.md](QUICKSTART.md)**: Quick start guide

## 📝 License

This project is for educational purposes.

## 👥 Author

Created for class project demonstration.

## 🙏 Acknowledgments

- LangGraph team for the excellent framework
- OpenAI for the language models
- Streamlit for the UI framework
- Kaggle and Twitter for providing customer support datasets

---

**Note**: This project requires an OpenAI API key and will incur API usage costs based on the number of queries processed.


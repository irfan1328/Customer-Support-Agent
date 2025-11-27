# 🚀 Quick Start Guide

Get your Customer Support Agent up and running in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Set Up API Key

1. Create a `.env` file in the project root
2. Add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

Get your API key from: https://platform.openai.com/api-keys

## Step 3: Run the Application

### Option A: Web UI (Recommended)
```bash
streamlit run app.py
```

This will open a browser window with the interactive interface.

### Option B: Python Script
```bash
python customer_support_agent.py
```

### Option C: Jupyter Notebook
```bash
jupyter notebook customer_support_agent_langgraph.ipynb
```

## Step 4: Test It Out!

Try these example queries:
- "My internet connection keeps dropping"
- "Where can I find my receipt?"
- "What are your business hours?"

## 🎉 You're Ready!

The agent will:
1. Categorize your query (Technical/Billing/General)
2. Analyze sentiment (Positive/Neutral/Negative)
3. Generate an appropriate response
4. Escalate negative queries to human agents

## Need Help?

Check the full [README.md](README.md) for detailed documentation.


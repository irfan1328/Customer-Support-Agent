# 🐍 Conda Setup Guide

This guide explains how to set up the Customer Support Agent project using Conda.

## Prerequisites

- Anaconda or Miniconda installed on your system
- OpenAI API key

## Quick Setup

### Step 1: Extract the Files

```bash
unzip customer-support-agent-conda-setup.zip
cd customer-support-agent-conda-setup
```

### Step 2: Create Conda Environment

Using the `environment.yml` file:

```bash
conda env create -f environment.yml
```

Or manually:

```bash
conda create -n customer-support-agent python=3.10
conda activate customer-support-agent
pip install -r requirements.txt
```

### Step 3: Activate the Environment

```bash
conda activate customer-support-agent
```

### Step 4: Set Up Environment Variables

Create a `.env` file in the project root:

```bash
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

Replace `your_api_key_here` with your actual OpenAI API key.

### Step 5: Run the Application

**Option A: Streamlit Web UI (Recommended)**
```bash
streamlit run app.py
```

**Option B: Python Script**
```bash
python customer_support_agent.py
```

**Option C: Jupyter Notebook**
```bash
jupyter notebook customer_support_agent_langgraph.ipynb
```

## Managing the Environment

### Deactivate Environment
```bash
conda deactivate
```

### Remove Environment
```bash
conda env remove -n customer-support-agent
```

### Update Environment
```bash
conda env update -f environment.yml --prune
```

## Troubleshooting

1. **Environment not found**: Make sure you've created it with `conda env create -f environment.yml`
2. **Package conflicts**: Try updating conda: `conda update conda`
3. **Permission errors**: Make sure you have write permissions in your conda installation directory

## Additional Resources

- See [README.md](README.md) for full project documentation
- See [QUICKSTART.md](QUICKSTART.md) for quick start instructions
- See [DATASET_GUIDE.md](DATASET_GUIDE.md) for dataset information


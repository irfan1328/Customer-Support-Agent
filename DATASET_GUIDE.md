# 📊 Dataset Guide

This guide explains how to use different datasets with the Customer Support Agent.

## Current Dataset

The project includes a sample dataset: `data/customer_support_dataset.json` with 20 queries.

## Twitter Customer Support Dataset

### Why Twitter Datasets?

Twitter datasets are excellent for customer support projects because:
- ✅ **Real-world data**: Actual customer support interactions
- ✅ **Large volume**: Millions of examples available
- ✅ **Diverse topics**: Covers all categories (Technical, Billing, General)
- ✅ **Natural language**: Real customer language patterns
- ✅ **Free**: Many datasets available for free

### Where to Download

#### 1. Kaggle (Recommended)
- **URL**: https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter
- **Size**: Over 3 million tweets
- **Format**: CSV
- **Cost**: Free (requires Kaggle account)
- **Description**: Tweets and replies from major brands' customer support accounts

**Steps to Download:**
1. Create a free Kaggle account
2. Go to the dataset page
3. Click "Download" button
4. Extract the CSV file

#### 2. Papers with Code
- **URL**: https://paperswithcode.com/dataset/customer-support-on-twitter
- **Academic datasets** with research papers
- Various formats available

#### 3. Hugging Face
- **URL**: https://huggingface.co/datasets
- Search for: "customer support", "twitter support", "helpdesk"
- Many pre-processed datasets available

### Converting Twitter Data

#### Step 1: Install Dependencies

```bash
pip install pandas
```

#### Step 2: Run Conversion Script

```bash
# Basic conversion
python convert_twitter_dataset.py path/to/twitter_data.csv

# Advanced: Specify output and limit rows
python convert_twitter_dataset.py \
    path/to/twitter_data.csv \
    data/twitter_dataset.json \
    2000
```

**Parameters:**
- `csv_path`: Path to your Twitter CSV file
- `output_path`: (Optional) Output JSON file path (default: `data/twitter_dataset.json`)
- `max_rows`: (Optional) Maximum rows to process (default: 1000)

#### Step 3: What the Script Does

1. **Reads CSV**: Automatically detects text column
2. **Cleans Text**: 
   - Removes URLs
   - Removes @mentions
   - Removes hashtags
   - Cleans whitespace
3. **Infers Category**: Uses keyword matching for Technical/Billing/General
4. **Infers Sentiment**: Uses keyword matching for Positive/Neutral/Negative
5. **Saves JSON**: Creates compatible JSON file

#### Step 4: Use the Dataset

```python
from customer_support_agent import load_dataset

# Load your converted dataset
dataset = load_dataset("data/twitter_dataset.json")

# Use in your code
for item in dataset:
    query = item['query']
    category = item['category']
    sentiment = item['sentiment']
    # Process...
```

### CSV Format Requirements

The conversion script works with CSV files that have:
- A text column (auto-detected from: `text`, `tweet`, `message`, `content`, `body`, `query`)
- Optional: Author/user columns

**Example CSV structure:**
```csv
text,author_id,created_at
"My internet is not working",12345,2024-01-01
"Where is my receipt?",67890,2024-01-02
```

### Customizing Category/Sentiment Inference

Edit `convert_twitter_dataset.py` to customize:

```python
def infer_category(text: str) -> str:
    """Add your own keywords here"""
    technical_keywords = ['your', 'custom', 'keywords']
    # ...
```

## Other Dataset Sources

### 1. Synthetic Data
Create your own test data:
```python
queries = [
    {"id": 1, "query": "Your query here", "category": "Technical", "sentiment": "Neutral"}
]
```

### 2. Reddit Data
- Subreddits: r/techsupport, r/billing, r/customerservice
- Use Reddit API to collect data
- Convert to JSON format

### 3. Stack Overflow
- Technical questions from Stack Overflow
- Use Stack Exchange API
- Filter for support-related questions

### 4. Custom Company Data
- Export from your helpdesk system
- Convert to JSON format
- Use directly with the agent

## Dataset Statistics

After conversion, you'll see statistics like:

```
📊 Dataset Statistics:
Total Queries: 2000

Category Distribution:
  - Technical: 800
  - Billing: 600
  - General: 600

Sentiment Distribution:
  - Positive: 400
  - Neutral: 1000
  - Negative: 600
```

## Tips

1. **Start Small**: Test with 100-1000 rows first
2. **Review Results**: Check if category/sentiment inference is accurate
3. **Adjust Keywords**: Modify inference functions for better accuracy
4. **Combine Sources**: Mix Twitter data with your own data
5. **Validate**: Manually check a sample of converted data

## Troubleshooting

### "Could not find text column"
- Check your CSV column names
- The script looks for: `text`, `tweet`, `message`, `content`, `body`, `query`
- Rename your column to match, or modify the script

### "File not found"
- Check the file path
- Use absolute path if needed: `/full/path/to/file.csv`

### "Encoding error"
- The script tries UTF-8 first, then Latin-1
- If issues persist, convert CSV to UTF-8 manually

### Low accuracy after conversion
- The keyword-based inference is basic
- Consider using the agent itself to categorize (slower but more accurate)
- Or manually review and adjust categories

## Example Workflow

```bash
# 1. Download dataset from Kaggle
# 2. Extract CSV file

# 3. Convert to JSON
python convert_twitter_dataset.py ~/Downloads/twitter_support.csv data/twitter_dataset.json 1000

# 4. Test the dataset
python -c "from customer_support_agent import load_dataset; print(len(load_dataset('data/twitter_dataset.json')))"

# 5. Use in Streamlit app
streamlit run app.py
# The app will automatically load the dataset
```

## Next Steps

1. Download a Twitter dataset
2. Convert it using the script
3. Test with the Streamlit UI
4. Run batch tests to see accuracy
5. Fine-tune if needed

Happy testing! 🚀


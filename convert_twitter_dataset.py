"""
Convert Twitter Customer Support Dataset to JSON Format
This script converts Twitter customer support CSV data to our JSON format
"""

import pandas as pd
import json
import re
from typing import List, Dict
import os

def clean_tweet(text: str) -> str:
    """Clean tweet text by removing URLs, mentions, and extra whitespace."""
    if pd.isna(text):
        return ""
    
    text = str(text)
    # Remove URLs
    text = re.sub(r'http\S+|www.\S+', '', text)
    # Remove mentions
    text = re.sub(r'@\w+', '', text)
    # Remove hashtags
    text = re.sub(r'#\w+', '', text)
    # Remove extra whitespace
    text = ' '.join(text.split())
    return text.strip()

def infer_category(text: str) -> str:
    """Infer category from tweet text using keywords."""
    text_lower = text.lower()
    
    # Technical keywords
    technical_keywords = ['login', 'password', 'account', 'app', 'website', 'error', 'bug', 
                         'crash', 'connection', 'internet', 'software', 'technical', 'tech',
                         'download', 'install', 'update', 'reset', 'access', 'server']
    
    # Billing keywords
    billing_keywords = ['payment', 'charge', 'billing', 'invoice', 'receipt', 'refund', 
                       'subscription', 'price', 'cost', 'fee', 'paid', 'money', 'credit',
                       'card', 'transaction', 'purchase', 'order', 'bill']
    
    technical_score = sum(1 for keyword in technical_keywords if keyword in text_lower)
    billing_score = sum(1 for keyword in billing_keywords if keyword in text_lower)
    
    if technical_score > billing_score and technical_score > 0:
        return "Technical"
    elif billing_score > 0:
        return "Billing"
    else:
        return "General"

def infer_sentiment(text: str) -> str:
    """Infer sentiment from tweet text using keywords."""
    text_lower = text.lower()
    
    # Positive keywords
    positive_keywords = ['thank', 'thanks', 'great', 'excellent', 'awesome', 'love', 
                        'amazing', 'perfect', 'good', 'happy', 'appreciate', 'wonderful']
    
    # Negative keywords
    negative_keywords = ['hate', 'terrible', 'awful', 'worst', 'bad', 'angry', 'frustrated',
                        'disappointed', 'horrible', 'sucks', 'problem', 'issue', 'broken',
                        'not working', 'can\'t', 'cannot', 'fail', 'failed']
    
    positive_score = sum(1 for keyword in positive_keywords if keyword in text_lower)
    negative_score = sum(1 for keyword in negative_keywords if keyword in text_lower)
    
    if negative_score > positive_score and negative_score > 0:
        return "Negative"
    elif positive_score > 0:
        return "Positive"
    else:
        return "Neutral"

def convert_twitter_csv_to_json(csv_path: str, output_path: str = "data/twitter_dataset.json", 
                                 max_rows: int = 1000, min_length: int = 10):
    """
    Convert Twitter customer support CSV to our JSON format.
    
    Args:
        csv_path: Path to the Twitter CSV file
        output_path: Output JSON file path
        max_rows: Maximum number of rows to process
        min_length: Minimum tweet length to include
    """
    print(f"📖 Reading CSV file: {csv_path}")
    
    try:
        # Try reading with different encodings
        try:
            df = pd.read_csv(csv_path, encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(csv_path, encoding='latin-1')
        
        print(f"✅ Loaded {len(df)} rows from CSV")
        
        # Common column names in Twitter datasets
        text_columns = ['text', 'tweet', 'message', 'content', 'body', 'query']
        author_columns = ['author_id', 'user_id', 'author', 'username']
        
        # Find text column
        text_col = None
        for col in text_columns:
            if col in df.columns:
                text_col = col
                break
        
        if text_col is None:
            print("❌ Could not find text column. Available columns:", df.columns.tolist())
            print("Please specify the text column name manually.")
            return
        
        print(f"📝 Using '{text_col}' as text column")
        
        # Process rows
        converted_data = []
        processed = 0
        
        for idx, row in df.iterrows():
            if processed >= max_rows:
                break
            
            text = clean_tweet(row[text_col])
            
            # Skip if text is too short
            if len(text) < min_length:
                continue
            
            # Create entry
            entry = {
                "id": processed + 1,
                "query": text,
                "category": infer_category(text),
                "sentiment": infer_sentiment(text)
            }
            
            # Add author info if available
            for col in author_columns:
                if col in df.columns and not pd.isna(row[col]):
                    entry["author"] = str(row[col])
                    break
            
            converted_data.append(entry)
            processed += 1
            
            if processed % 100 == 0:
                print(f"  Processed {processed} rows...")
        
        # Create output directory if it doesn't exist
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Save to JSON
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(converted_data, f, indent=2, ensure_ascii=False)
        
        print(f"\n✅ Successfully converted {len(converted_data)} tweets to JSON")
        print(f"📁 Saved to: {output_path}")
        
        # Print statistics
        categories = {}
        sentiments = {}
        for item in converted_data:
            cat = item.get('category', 'Unknown')
            sent = item.get('sentiment', 'Unknown')
            categories[cat] = categories.get(cat, 0) + 1
            sentiments[sent] = sentiments.get(sent, 0) + 1
        
        print("\n📊 Dataset Statistics:")
        print(f"Total Queries: {len(converted_data)}")
        print(f"\nCategory Distribution:")
        for cat, count in categories.items():
            print(f"  - {cat}: {count}")
        print(f"\nSentiment Distribution:")
        for sent, count in sentiments.items():
            print(f"  - {sent}: {count}")
        
    except FileNotFoundError:
        print(f"❌ File not found: {csv_path}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()

def download_sample_info():
    """Print information about where to download Twitter datasets."""
    print("=" * 80)
    print("📥 Where to Download Twitter Customer Support Datasets")
    print("=" * 80)
    print("\n1. Kaggle - Customer Support on Twitter")
    print("   URL: https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter")
    print("   Description: Over 3 million tweets and replies from major brands")
    print("   Format: CSV")
    print("\n2. Papers with Code")
    print("   URL: https://paperswithcode.com/dataset/customer-support-on-twitter")
    print("   Description: Academic dataset with customer support interactions")
    print("\n3. Hugging Face Datasets")
    print("   URL: https://huggingface.co/datasets")
    print("   Search for: 'customer support twitter' or 'helpdesk'")
    print("\n" + "=" * 80)
    print("\n💡 Usage Example:")
    print("   python convert_twitter_dataset.py data/twitter_data.csv")
    print("\n" + "=" * 80)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python convert_twitter_dataset.py <csv_file_path> [output_path] [max_rows]")
        print("\nExample:")
        print("  python convert_twitter_dataset.py data/twitter_data.csv")
        print("  python convert_twitter_dataset.py data/twitter_data.csv data/twitter_dataset.json 500")
        print("\n" + "=" * 80)
        download_sample_info()
        sys.exit(1)
    
    csv_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "data/twitter_dataset.json"
    max_rows = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
    
    convert_twitter_csv_to_json(csv_path, output_path, max_rows)


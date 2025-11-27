"""
Download Twitter Customer Support Dataset
Downloads a sample Twitter customer support dataset and saves it as CSV
"""

import os
import pandas as pd
from datasets import load_dataset

def download_twitter_dataset(output_path="data/twitter_data.csv", max_rows=5000):
    """
    Download Twitter customer support dataset from Hugging Face.
    
    Args:
        output_path: Path to save the CSV file
        max_rows: Maximum number of rows to download
    """
    print("📥 Downloading Twitter Customer Support Dataset...")
    
    try:
        # Try loading a popular Twitter customer support dataset
        # Common dataset names on Hugging Face
        dataset_names = [
            "ThoughtVector/twitter_customer_support",
            "customer_support_on_twitter",
            "twitter_customer_support",
        ]
        
        dataset = None
        for name in dataset_names:
            try:
                print(f"  Trying to load: {name}")
                dataset = load_dataset(name, split="train", streaming=False)
                print(f"✅ Successfully loaded: {name}")
                break
            except Exception as e:
                print(f"  ❌ Failed: {str(e)[:100]}")
                continue
        
        if dataset is None:
            # If none of the above work, try creating a sample dataset
            print("\n⚠️  Could not find a pre-existing dataset.")
            print("Creating a sample dataset from available sources...")
            create_sample_dataset(output_path, max_rows)
            return
        
        # Convert to pandas DataFrame
        print(f"\n📊 Converting dataset to DataFrame...")
        df = dataset.to_pandas()
        
        # If dataset has multiple columns, find the text column
        print(f"  Dataset columns: {list(df.columns)}")
        
        # Limit rows if specified
        if max_rows and len(df) > max_rows:
            df = df.head(max_rows)
        
        # Create output directory
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Save to CSV
        df.to_csv(output_path, index=False, encoding='utf-8')
        print(f"\n✅ Successfully downloaded and saved {len(df)} rows")
        print(f"📁 Saved to: {output_path}")
        
        return output_path
        
    except Exception as e:
        print(f"\n❌ Error downloading dataset: {str(e)}")
        print("\nCreating a sample dataset instead...")
        create_sample_dataset(output_path, max_rows)
        return output_path

def create_sample_dataset(output_path="data/twitter_data.csv", max_rows=1000):
    """
    Create a sample Twitter customer support dataset.
    """
    print("📝 Creating sample Twitter customer support dataset...")
    
    # Sample customer support tweets
    sample_tweets = [
        {"text": "I can't log into my account, keeps saying password incorrect", "author_id": "user_001"},
        {"text": "Thank you for your help, the issue is now resolved!", "author_id": "user_002"},
        {"text": "My payment was charged twice, can I get a refund?", "author_id": "user_003"},
        {"text": "The app keeps crashing when I try to upload a photo", "author_id": "user_004"},
        {"text": "Great service! Everything worked perfectly.", "author_id": "user_005"},
        {"text": "How do I reset my password? I forgot it.", "author_id": "user_006"},
        {"text": "I'm having trouble with the billing page, it won't load", "author_id": "user_007"},
        {"text": "Thank you so much for the quick response!", "author_id": "user_008"},
        {"text": "Can you help me cancel my subscription?", "author_id": "user_009"},
        {"text": "The website is down, I can't access my account", "author_id": "user_010"},
        {"text": "I love your service, keep up the great work!", "author_id": "user_011"},
        {"text": "My order hasn't arrived yet, can you check the status?", "author_id": "user_012"},
        {"text": "There's a bug in the latest update, please fix it", "author_id": "user_013"},
        {"text": "How long does shipping usually take?", "author_id": "user_014"},
        {"text": "I want to change my email address on file", "author_id": "user_015"},
    ]
    
    # Expand the sample data to reach max_rows
    expanded_data = []
    for i in range(max_rows):
        tweet = sample_tweets[i % len(sample_tweets)].copy()
        tweet['text'] = f"{tweet['text']} (Sample {i+1})"
        tweet['author_id'] = f"{tweet['author_id']}_{i}"
        expanded_data.append(tweet)
    
    df = pd.DataFrame(expanded_data)
    
    # Create output directory
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save to CSV
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"✅ Created sample dataset with {len(df)} rows")
    print(f"📁 Saved to: {output_path}")
    
    return output_path

if __name__ == "__main__":
    import sys
    
    output_path = sys.argv[1] if len(sys.argv) > 1 else "data/twitter_data.csv"
    max_rows = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    
    download_twitter_dataset(output_path, max_rows)


from bs4 import BeautifulSoup
import os
import glob
import re

DOCS_PATH = os.getenv("SUMO_DOCS_PATH", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sumo_documentation", "docs"))

if not os.path.exists(DOCS_PATH):
    print(f"Warning: Documentation path not found: {DOCS_PATH}")
    print("Please set the SUMO_DOCS_PATH environment variable to your 'sumo/docs' directory.")

def extract_text_from_html(file_path):
    """Reads an HTML file and returns clean text."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            soup = BeautifulSoup(f, 'html.parser')
            # Kill all script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            text = soup.get_text(separator=' ')
            # Break into lines and remove leading and trailing space on each
            lines = (line.strip() for line in text.splitlines())
            # Break multi-headlines into a line each
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            # Drop blank lines
            text = '\n'.join(chunk for chunk in chunks if chunk)
            return text
    except Exception as e:
        return f"Error reading {file_path}: {e}"

def search_docs(query, limit=3):
    """
    Searches the SUMO documentation for the query.
    Returns a list of strings (content of matching docs).
    """
    query = query.lower()
    matches = []
    
    # Split query into keywords to allow fuzzy matching
    keywords = [w for w in query.split() if len(w) > 3]
    
    scored_files = []
    
    for file_path in files:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read().lower()
                
                # New scoring: Sum of keyword occurrences
                if not keywords:
                    # Fallback for short queries
                    score = content.count(query)
                else:
                    score = sum(content.count(word) for word in keywords)
                
                if score > 0:
                    scored_files.append((score, file_path))
        except:
            continue
            
    # Sort by score descending
    scored_files.sort(key=lambda x: x[0], reverse=True)
    
    # Get top results
    top_files = scored_files[:limit]
    
    results = []
    for score, file_path in top_files:
        text = extract_text_from_html(file_path)
        filename = os.path.basename(file_path)
        # Add a header to identify the source
        results.append(f"--- SOURCE: {filename} (Score: {score}) ---\n{text[:8000]}") # Limit text size
        
    if not results:
        return [f"No documentation found for '{query}'."]
        
    return results

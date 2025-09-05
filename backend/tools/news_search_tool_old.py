import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, List
from .base_tool import SentimentTool

class NewsSearchTool(SentimentTool):
    name: str = "news_search"
    description: str = """
    Search and extract news articles from multiple sources and countries.
    Input: {"topic": "news topic", "countries": ["US", "UK"], "max_sources": 20}
    """
    
    def setup_clients(self):
        pass  # News sources and headers created in execute method
    
    def execute(self, topic: str, countries: List[str] = None, max_sources: int = 20) -> Dict[str, Any]:
        if not countries:
            countries = ["US", "UK", "IN"]
        
        # Create news sources and headers locally
        news_sources = {
            "US": ["https://www.reuters.com", "https://www.bbc.com/news"],
            "UK": ["https://www.theguardian.com", "https://www.bbc.co.uk"],
            "IN": ["https://timesofindia.indiatimes.com", "https://www.thehindu.com"]
        }
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        articles = []
        sources_accessed = 0
        
        for country in countries:
            if country in news_sources:
                for source_url in news_sources[country]:
                    if sources_accessed >= max_sources:
                        break
                    
                    try:
                        # Simple search simulation - in real implementation would use RSS/APIs
                        response = requests.get(f"{source_url}/search?q={topic}", 
                                              headers=headers, timeout=10)
                        
                        if response.status_code == 200:
                            soup = BeautifulSoup(response.content, 'html.parser')
                            # Extract article titles and snippets
                            for article in soup.find_all(['article', 'div'], limit=5):
                                title = article.find(['h1', 'h2', 'h3'])
                                if title:
                                    articles.append({
                                        "title": title.get_text().strip(),
                                        "source": source_url,
                                        "country": country,
                                        "snippet": article.get_text()[:200]
                                    })
                        
                        sources_accessed += 1
                    except Exception:
                        continue
        
        return {
            "success": True,
            "articles": articles,
            "sources_accessed": sources_accessed,
            "countries_analyzed": countries,
            "topic": topic
        }
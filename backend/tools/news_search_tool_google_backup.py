import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, List
import time
import logging
from .base_tool import SentimentTool

logger = logging.getLogger(__name__)

class NewsSearchTool(SentimentTool):
    name: str = "news_search"
    description: str = """
    Search news articles using Google search for multiple countries.
    Input: {"topic": "news topic", "countries": ["US", "UK"], "max_sources": 5}
    """
    
    def setup_clients(self):
        pass
    
    def execute(self, topic: str, countries: List[str] = None, max_sources: int = 5) -> Dict[str, Any]:
        """Execute news search using Google search for the given topic"""
        try:
            if not countries:
                countries = ["US", "UK"]
            
            all_articles = []
            
            for country in countries[:3]:  # Limit to 3 countries
                country_articles = self._google_search_news(topic, country)
                all_articles.extend(country_articles)
            
            # Remove duplicates and limit results
            unique_articles = self._remove_duplicates(all_articles)
            limited_articles = unique_articles[:max_sources]
            
            return {
                "success": True,
                "articles": limited_articles,
                "total_found": len(limited_articles),
                "countries_searched": countries[:3]
            }
            
        except Exception as e:
            logger.error(f"News search failed: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "articles": []
            }
    
    def _google_search_news(self, topic: str, country: str) -> List[Dict]:
        """Search for news ensuring diverse sources across political spectrum"""
        articles = []
        
        # Define sources by political leaning for each country
        diverse_sources = self._get_diverse_sources(country)
        
        # Search each source category to ensure balance
        for category, sources in diverse_sources.items():
            for source in sources:
                try:
                    source_articles = self._search_specific_source(topic, source, country)
                    articles.extend(source_articles)
                    time.sleep(1)  # Rate limiting
                except Exception as e:
                    logger.warning(f"Failed to search {source}: {str(e)}")
                    continue
        
        # If we got very few articles, try general search as backup
        if len(articles) < 3:
            try:
                backup_articles = self._general_google_search(topic, country)
                articles.extend(backup_articles)
            except Exception as e:
                logger.error(f"Backup search failed: {str(e)}")
        
        return articles[:8]  # More articles for better diversity
    
    def _parse_google_results(self, html_content: str, country: str) -> List[Dict]:
        """Parse Google search results to extract news articles"""
        articles = []
        
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Find news result divs (Google's structure)
            news_results = soup.find_all('div', class_='g') or soup.find_all('article')
            
            for result in news_results[:5]:
                try:
                    # Extract title
                    title_elem = result.find('h3') or result.find('a')
                    title = title_elem.get_text().strip() if title_elem else "No title"
                    
                    # Extract URL
                    link_elem = result.find('a', href=True)
                    url = link_elem['href'] if link_elem else "No URL"
                    
                    # Clean Google redirect URLs
                    if url.startswith('/url?q='):
                        url = url.split('/url?q=')[1].split('&')[0]
                    
                    # Extract snippet
                    snippet_elem = result.find('span') or result.find('div', class_='s')
                    snippet = snippet_elem.get_text().strip() if snippet_elem else "No snippet"
                    
                    # Extract source
                    source = self._extract_source_from_url(url)
                    
                    if title != "No title" and url != "No URL":
                        articles.append({
                            "title": title[:200],  # Limit title length
                            "url": url,
                            "snippet": snippet[:300],  # Limit snippet length
                            "source": source,
                            "country": country,
                            "published_date": "Recent",
                            "search_method": "Google News Search"
                        })
                        
                except Exception as e:
                    logger.warning(f"Failed to parse search result: {str(e)}")
                    continue
                    
        except Exception as e:
            logger.error(f"Failed to parse Google results: {str(e)}")
        
        return articles
    
    def _extract_source_from_url(self, url: str) -> str:
        """Extract source name from URL"""
        try:
            from urllib.parse import urlparse
            domain = urlparse(url).netloc.lower()
            
            # Map common domains to readable names (diverse political spectrum)
            source_map = {
                'bbc.com': 'BBC',
                'bbc.co.uk': 'BBC', 
                'cnn.com': 'CNN',
                'foxnews.com': 'Fox News',
                'reuters.com': 'Reuters',
                'ap.org': 'Associated Press',
                'npr.org': 'NPR',
                'theguardian.com': 'The Guardian',
                'nytimes.com': 'New York Times',
                'washingtonpost.com': 'Washington Post',
                'wsj.com': 'Wall Street Journal',
                'nypost.com': 'New York Post',
                'breitbart.com': 'Breitbart',
                'dailymail.co.uk': 'Daily Mail',
                'telegraph.co.uk': 'The Telegraph',
                'independent.co.uk': 'The Independent',
                'timesofindia.com': 'Times of India',
                'indiatimes.com': 'Times of India',
                'thehindu.com': 'The Hindu',
                'ndtv.com': 'NDTV',
                'republicworld.com': 'Republic World',
                'firstpost.com': 'Firstpost'
            }
            
            for domain_key, source_name in source_map.items():
                if domain_key in domain:
                    return source_name
            
            # Return cleaned domain if not in map
            return domain.replace('www.', '').replace('.com', '').title()
            
        except:
            return "Unknown Source"
    
    def _get_google_domain(self, country: str) -> str:
        """Get country-specific Google domain"""
        domains = {
            "US": "google.com",
            "UK": "google.co.uk", 
            "IN": "google.co.in"
        }
        return domains.get(country, "google.com")
    
    def _get_diverse_sources(self, country: str) -> Dict[str, List[str]]:
        """Get sources categorized by political leaning for balanced coverage"""
        sources = {
            "US": {
                "left": ["cnn.com", "npr.org", "washingtonpost.com"],
                "center": ["reuters.com", "ap.org", "bbc.com"],
                "right": ["foxnews.com", "wsj.com", "nypost.com"]
            },
            "UK": {
                "left": ["theguardian.com", "independent.co.uk"],
                "center": ["bbc.co.uk", "reuters.com"],
                "right": ["dailymail.co.uk", "telegraph.co.uk"]
            },
            "IN": {
                "left": ["thehindu.com", "ndtv.com"],
                "center": ["timesofindia.indiatimes.com", "firstpost.com"],
                "right": ["republicworld.com"]
            }
        }
        return sources.get(country, sources["US"])
    
    def _search_specific_source(self, topic: str, source: str, country: str) -> List[Dict]:
        """Search Google for articles from a specific source"""
        try:
            query = f'{topic} site:{source}'
            google_domain = self._get_google_domain(country)
            search_url = f"https://{google_domain}/search"
            
            params = {
                'q': query,
                'tbm': 'nws',
                'num': 2,  # 2 articles per source
                'gl': country.lower(),
                'hl': 'en'
            }
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(search_url, params=params, headers=headers, timeout=10)
            
            if response.status_code == 200:
                return self._parse_google_results(response.text, country)
            
        except Exception as e:
            logger.warning(f"Source-specific search failed for {source}: {str(e)}")
        
        return []
    
    def _general_google_search(self, topic: str, country: str) -> List[Dict]:
        """General Google search as backup"""
        query = f'{topic} news'
        google_domain = self._get_google_domain(country)
        search_url = f"https://{google_domain}/search"
        
        params = {
            'q': query,
            'tbm': 'nws',
            'num': 5,
            'gl': country.lower(),
            'hl': 'en'
        }
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(search_url, params=params, headers=headers, timeout=10)
        
        if response.status_code == 200:
            return self._parse_google_results(response.text, country)
        
        return []
    
    def _remove_duplicates(self, articles: List[Dict]) -> List[Dict]:
        """Remove duplicate articles based on title similarity"""
        unique_articles = []
        seen_titles = set()
        
        for article in articles:
            title_key = article.get('title', '').lower()[:50]  # First 50 chars
            if title_key not in seen_titles:
                seen_titles.add(title_key)
                unique_articles.append(article)
        
        return unique_articles
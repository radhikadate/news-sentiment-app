import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, List
import time
import logging
import xml.etree.ElementTree as ET
from .base_tool import SentimentTool

logger = logging.getLogger(__name__)

class NewsSearchTool(SentimentTool):
    name: str = "news_search"
    description: str = """
    Search news articles using RSS feeds from diverse sources.
    Input: {"topic": "news topic", "countries": ["US", "UK"], "max_sources": 5}
    """
    
    def setup_clients(self):
        pass
    
    def execute(self, topic: str, countries: List[str] = None, max_sources: int = 5) -> Dict[str, Any]:
        """Execute news search using RSS feeds"""
        try:
            if not countries:
                countries = ["US", "UK"]
            
            all_articles = []
            
            for country in countries[:3]:  # Limit to 3 countries
                country_articles = self._fetch_rss_articles(topic, country)
                all_articles.extend(country_articles)
            
            # Remove duplicates and limit results
            unique_articles = self._remove_duplicates(all_articles)
            limited_articles = unique_articles[:max_sources]
            
            return {
                "success": True,
                "articles": limited_articles,
                "total_found": len(limited_articles),
                "countries_searched": countries[:3],
                "method": "RSS Feeds"
            }
            
        except Exception as e:
            logger.error(f"RSS news search failed: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "articles": []
            }
    
    def _fetch_rss_articles(self, topic: str, country: str) -> List[Dict]:
        """Fetch articles from RSS feeds for a specific country"""
        articles = []
        rss_sources = self._get_rss_sources(country)
        
        for source_name, rss_url in rss_sources.items():
            try:
                logger.info(f"Fetching RSS from {source_name}: {rss_url}")
                
                # Fetch RSS feed
                response = requests.get(rss_url, timeout=10, headers={
                    'User-Agent': 'Mozilla/5.0 (compatible; NewsBot/1.0)'
                })
                
                if response.status_code == 200:
                    # Parse RSS feed using ElementTree
                    try:
                        root = ET.fromstring(response.content)
                        items = root.findall('.//item') or root.findall('.//{http://www.w3.org/2005/Atom}entry')
                        
                        # Filter articles by topic relevance
                        for item in items[:5]:  # Top 5 articles per source
                            article_data = self._parse_rss_item(item, source_name, country)
                            if article_data and self._is_relevant_to_topic(article_data, topic):
                                articles.append(article_data)
                                
                    except ET.ParseError as e:
                        logger.warning(f"Failed to parse RSS XML from {source_name}: {str(e)}")
                        continue
                
                # Rate limiting between RSS requests
                time.sleep(0.5)
                
            except Exception as e:
                logger.warning(f"Failed to fetch RSS from {source_name}: {str(e)}")
                continue
        
        return articles
    
    def _get_rss_sources(self, country: str) -> Dict[str, str]:
        """Get RSS feed URLs for each country"""
        sources = {
            "US": {
                "CNN": "http://rss.cnn.com/rss/edition.rss",
                "Fox News": "https://moxie.foxnews.com/google-publisher/latest.xml",
                "Reuters": "https://www.reuters.com/rssFeed/topNews",
                "AP News": "https://rsshub.app/ap/topics/apf-topnews",
                "NPR": "https://feeds.npr.org/1001/rss.xml"
            },
            "UK": {
                "BBC": "http://feeds.bbci.co.uk/news/rss.xml",
                "The Guardian": "https://www.theguardian.com/world/rss",
                "The Sun": "https://www.thesun.co.uk/feed/",
                "Telegraph": "https://www.telegraph.co.uk/rss.xml"
            },
            "IN": {
                "Times Now": "https://www.timesnownews.com/rss.xml",
                "The Hindu": "https://www.thehindu.com/news/national/?service=rss",
                "NDTV": "https://feeds.feedburner.com/NDTV-LatestNews",
                "Firstpost World": "https://www.firstpost.com/commonfeeds/v1/mfp/rss/world.xml",
                "Firstpost India": "https://www.firstpost.com/commonfeeds/v1/mfp/rss/india.xml",
                "Zee News": "https://zeenews.india.com/rss/india-national-news.xml"
            }
        }
        return sources.get(country, {})
    
    def _parse_rss_item(self, item, source_name: str, country: str) -> Dict:
        """Parse individual RSS item using ElementTree"""
        try:
            title = self._get_element_text(item, ['title'])
            link = self._get_element_text(item, ['link', 'guid'])
            description = self._get_element_text(item, ['description', 'summary', 'content'])
            pub_date = self._get_element_text(item, ['pubDate', 'published', 'updated'])
            
            # Clean HTML from description
            import re
            if description:
                description = re.sub(r'<[^>]+>', '', description)
            
            return {
                "title": (title or 'No title')[:200],
                "url": link or 'No URL',
                "snippet": (description or 'No description')[:300],
                "source": source_name,
                "country": country,
                "published_date": pub_date or 'Recent',
                "search_method": "RSS Feed"
            }
        except Exception as e:
            logger.warning(f"Failed to parse RSS item: {str(e)}")
            return None
    
    def _get_element_text(self, item, tag_names: List[str]) -> str:
        """Get text from first matching XML element"""
        for tag_name in tag_names:
            element = item.find(tag_name)
            if element is not None and element.text:
                return element.text.strip()
        return ''
    
    def _is_relevant_to_topic(self, article_data: Dict, topic: str) -> bool:
        """Check if article is relevant to the search topic"""
        topic_words = topic.lower().split()
        
        # Check title and description for topic keywords
        title = article_data.get('title', '').lower()
        description = article_data.get('snippet', '').lower()
        
        text_to_search = f"{title} {description}"
        
        # Simple relevance check - at least one topic word must appear
        return any(word in text_to_search for word in topic_words if len(word) > 2)
    
    def _remove_duplicates(self, articles: List[Dict]) -> List[Dict]:
        """Remove duplicate articles based on title similarity"""
        unique_articles = []
        seen_titles = set()
        
        for article in articles:
            title_key = article.get('title', '').lower()[:50]  # First 50 chars
            if title_key not in seen_titles and title_key.strip():
                seen_titles.add(title_key)
                unique_articles.append(article)
        
        return unique_articles
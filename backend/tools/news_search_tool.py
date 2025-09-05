import requests
from bs4 import BeautifulSoup
from typing import Dict, Any, List
import time
import logging
import xml.etree.ElementTree as ET
import asyncio
import aiohttp
from .base_tool import SentimentTool

logger = logging.getLogger(__name__)

class NewsSearchTool(SentimentTool):
    name: str = "news_search"
    description: str = """
    Smart news search using LLM-based feed selection and multiple RSS sources.
    Input: {"topic": "news topic", "countries": ["US", "UK"], "max_sources": 5}
    """
    
    def setup_clients(self):
        pass
    
    def execute(self, topic: str, countries: List[str] = None, max_sources: int = 5) -> Dict[str, Any]:
        """Execute smart news search with LLM-based feed selection"""
        try:
            if not countries:
                countries = ["US", "UK"]
            
            all_articles = []
            
            for country in countries[:3]:  # Limit to 3 countries
                country_articles = self._smart_fetch_country_articles(topic, country)
                # Limit to max 10 articles per country
                country_articles = country_articles[:10]
                all_articles.extend(country_articles)
            
            # Remove duplicates and limit total to 30
            unique_articles = self._remove_duplicates(all_articles)
            limited_articles = unique_articles[:min(30, max_sources)]
            
            return {
                "success": True,
                "articles": limited_articles,
                "total_found": len(limited_articles),
                "countries_searched": countries[:3],
                "method": "Smart RSS + LLM Selection"
            }
            
        except Exception as e:
            logger.error(f"Smart news search failed: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "articles": []
            }
    
    def _smart_fetch_country_articles(self, topic: str, country: str) -> List[Dict]:
        """Smart fetch with LLM-based feed selection and fallbacks"""
        articles = []
        
        # Step 1: Get relevant feeds for this topic
        relevant_feeds = self._select_relevant_feeds(topic, country)
        
        # Step 2: Fetch from selected feeds
        for source_name, feed_url in relevant_feeds.items():
            try:
                source_articles = self._fetch_single_feed(feed_url, source_name, country, topic)
                logger.info(f"{source_name} ({country}): found {len(source_articles)} relevant articles")
                articles.extend(source_articles)
                time.sleep(0.3)  # Rate limiting
            except Exception as e:
                logger.warning(f"Failed to fetch from {source_name}: {str(e)}")
                continue
        
        # Step 3: LLM relevance filtering
        if articles:
            relevant_articles = self._llm_filter_articles(articles, topic, country)
            logger.info(f"{country}: {len(articles)} fetched → {len(relevant_articles)} relevant after LLM filtering")
            articles = relevant_articles
        
        # Step 4: Country-level fallback if we got nothing
        if len(articles) == 0:
            logger.info(f"No relevant articles from {country}, using Google fallback")
            articles = self._country_google_fallback(topic, country)
        
        return articles
    
    def _select_relevant_feeds(self, topic: str, country: str) -> Dict[str, str]:
        """Use LLM to select relevant feeds based on topic"""
        all_feeds = self._get_all_feeds(country)
        
        # Simple topic-based selection (can be enhanced with LLM later)
        topic_lower = topic.lower()
        selected_feeds = {}
        
        # Always include main/latest feeds
        for source, feeds in all_feeds.items():
            if isinstance(feeds, str):
                selected_feeds[source] = feeds
            elif isinstance(feeds, list):
                # Select relevant category feeds
                for feed_info in feeds:
                    feed_name = feed_info["name"].lower()
                    if self._is_feed_relevant(topic_lower, feed_name):
                        key = f"{source}_{feed_info['name']}"
                        selected_feeds[key] = feed_info["url"]
        
        logger.info(f"Selected {len(selected_feeds)} feeds for {country}: {list(selected_feeds.keys())}")
        return selected_feeds
        return selected_feeds
    
    def _is_feed_relevant(self, topic: str, feed_name: str) -> bool:
        """Determine if a feed is relevant to the topic"""
        # Political topics
        if any(word in topic for word in ["trump", "putin", "election", "summit", "president", "politics"]):
            if any(cat in feed_name for cat in ["politics", "world", "latest", "main"]):
                return True
        
        # International topics
        if any(word in topic for word in ["summit", "international", "global", "world"]):
            if any(cat in feed_name for cat in ["world", "latest", "main"]):
                return True
        
        # Business/Economic topics
        if any(word in topic for word in ["economy", "market", "business", "trade"]):
            if any(cat in feed_name for cat in ["business", "latest", "main"]):
                return True
        
        # Health topics
        if any(word in topic for word in ["health", "medical", "covid", "pandemic"]):
            if any(cat in feed_name for cat in ["health", "latest", "main"]):
                return True
        
        # Always include main/latest feeds
        if any(cat in feed_name for cat in ["latest", "main", "news"]):
            return True
        
        return False
    
    def _get_all_feeds(self, country: str) -> Dict[str, Any]:
        """Get all available feeds for a country"""
        feeds = {
            "US": {
                "CNN": "http://rss.cnn.com/rss/edition.rss",
                # "Fox News": "https://moxie.foxnews.com/google-publisher/latest.xml",  # Broken
                # "Reuters": "https://feeds.reuters.com/reuters/topNews",  # Broken
                # "AP News": "https://rsshub.app/ap/topics/apf-topnews",  # Broken
                "NPR": "https://feeds.npr.org/1001/rss.xml"
            },
            "UK": {
                "BBC": "http://feeds.bbci.co.uk/news/rss.xml",
                "The Guardian": "https://www.theguardian.com/world/rss",
                # "The Sun": "https://www.thesun.co.uk/feed/",  # Broken
                # "Telegraph": "https://www.telegraph.co.uk/rss.xml"  # Broken
            },
            "IN": {
                # "Times Now": "https://www.timesnownews.com/rss.xml",  # Broken
                "The Hindu": "https://www.thehindu.com/news/national/?service=rss",
                "NDTV": "https://feeds.feedburner.com/NDTV-LatestNews",
                "Firstpost": [
                    {"name": "World", "url": "https://www.firstpost.com/commonfeeds/v1/mfp/rss/world.xml"},
                    {"name": "India", "url": "https://www.firstpost.com/commonfeeds/v1/mfp/rss/india.xml"},
                    {"name": "Politics", "url": "https://www.firstpost.com/commonfeeds/v1/mfp/rss/politics.xml"},
                    {"name": "Business", "url": "https://www.firstpost.com/commonfeeds/v1/mfp/rss/business.xml"}
                ],
                # "Zee News": "https://zeenews.india.com/rss/india-national-news.xml"  # Broken
            }
        }
        return feeds.get(country, {})
    
    def _fetch_single_feed(self, feed_url: str, source_name: str, country: str, topic: str) -> List[Dict]:
        """Fetch articles from a single RSS feed"""
        articles = []
        
        try:
            logger.info(f"Fetching RSS from {source_name}: {feed_url}")
            
            response = requests.get(feed_url, timeout=10, headers={
                'User-Agent': 'Mozilla/5.0 (compatible; NewsBot/1.0)'
            })
            
            if response.status_code == 200:
                try:
                    root = ET.fromstring(response.content)
                    items = root.findall('.//item') or root.findall('.//{http://www.w3.org/2005/Atom}entry')
                    
                    for item in items[:5]:  # Get more articles for LLM filtering
                        article_data = self._parse_rss_item(item, source_name, country)
                        if article_data:
                            articles.append(article_data)
                            
                except ET.ParseError as e:
                    logger.warning(f"Failed to parse RSS XML from {source_name}: {str(e)}")
                    
        except Exception as e:
            logger.warning(f"Failed to fetch RSS from {source_name}: {str(e)}")
        
        return articles
    
    def _country_google_fallback(self, topic: str, country: str) -> List[Dict]:
        """Google fallback: get 1 right-leaning + 1 left-leaning source"""
        articles = []
        
        fallback_sources = {
            "US": {
                "right": "foxnews.com",
                "left": "cnn.com"
            },
            "UK": {
                "right": "dailymail.co.uk", 
                "left": "theguardian.com"
            },
            "IN": {
                "right": "republicworld.com",
                "left": "ndtv.com"
            }
        }
        
        if country in fallback_sources:
            for bias, domain in fallback_sources[country].items():
                try:
                    google_url = f"https://news.google.com/rss/search?q={topic.replace(' ', '+')}+when:24h+allinurl:{domain}"
                    fallback_articles = self._fetch_single_feed(google_url, f"Google_{domain}", country, topic)
                    articles.extend(fallback_articles[:1])  # 1 article per bias
                    logger.info(f"Google fallback for {domain}: found {len(fallback_articles)} articles")
                    time.sleep(1)
                except Exception as e:
                    logger.warning(f"Google fallback failed for {domain}: {str(e)}")
        
        return articles
    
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
                "search_method": "Smart RSS Feed"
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
        """Enhanced relevance check with meaningful content matching"""
        topic_lower = topic.lower()
        title = article_data.get('title', '').lower()
        description = article_data.get('snippet', '').lower()
        text_to_search = f"{title} {description}"
        
        # Extract meaningful keywords (exclude common/generic words)
        meaningful_words = self._extract_meaningful_keywords(topic_lower)
        
        if not meaningful_words:
            return False
        
        # Require at least 2 meaningful matches OR 1 very specific match
        matches = sum(1 for word in meaningful_words if word in text_to_search)
        
        # Very specific matches (proper nouns, unique terms)
        specific_matches = sum(1 for word in meaningful_words 
                             if len(word) > 5 and word in text_to_search)
        
        return matches >= 2 or specific_matches >= 1
    
    def _extract_meaningful_keywords(self, topic: str) -> List[str]:
        """Extract meaningful keywords, excluding generic words"""
        words = topic.split()
        
        # Common words to ignore
        ignore_words = {
            'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with',
            'by', 'from', 'up', 'about', 'into', 'through', 'during', 'before',
            'after', 'above', 'below', 'between', 'among', 'this', 'that', 'these',
            'those', 'news', 'live', 'updates', 'latest', 'breaking', 'report',
            '2024', '2025', '2026', '2023', '2022'  # Years are too generic
        }
        
        meaningful = []
        for word in words:
            word_clean = word.lower().strip('.,!?;:')
            if (len(word_clean) > 3 and 
                word_clean not in ignore_words and 
                not word_clean.isdigit()):
                meaningful.append(word_clean)
        
        return meaningful
    
    def _llm_filter_articles(self, articles: List[Dict], topic: str, country: str) -> List[Dict]:
        """Use LLM to filter articles for relevance to topic"""
        if not articles:
            return []
        
        try:
            # Prepare articles for LLM evaluation
            article_summaries = []
            for i, article in enumerate(articles):
                summary = {
                    "id": i,
                    "title": article.get('title', 'No title')[:100],
                    "snippet": article.get('snippet', 'No snippet')[:200],
                    "source": article.get('source', 'Unknown')
                }
                article_summaries.append(summary)
            
            # Create LLM prompt
            prompt = f"""Topic: {topic}

Evaluate these news articles for relevance to the topic. Return only the IDs of articles that are directly related to the topic.

Articles:
{self._format_articles_for_llm(article_summaries)}

Return format: Just the relevant article IDs as a comma-separated list (e.g., "0,2,5") or "none" if no articles are relevant.

Be strict - only include articles that are clearly about the topic, not just tangentially related."""
            
            # Call LLM
            from anthropic import Anthropic
            import os
            
            client = Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
            response = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=100,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Parse LLM response
            relevant_ids = self._parse_llm_response(response.content[0].text)
            
            # Return filtered articles
            filtered_articles = [articles[i] for i in relevant_ids if i < len(articles)]
            
            logger.info(f"LLM selected {len(filtered_articles)} relevant articles from {len(articles)} total")
            return filtered_articles  # Return all LLM-selected articles
            
        except Exception as e:
            logger.error(f"LLM filtering failed: {str(e)}")
            # Fallback to simple keyword matching
            return [a for a in articles if self._simple_keyword_match(a, topic)][:3]
    
    def _format_articles_for_llm(self, articles: List[Dict]) -> str:
        """Format articles for LLM evaluation"""
        formatted = []
        for article in articles:
            formatted.append(f"ID {article['id']}: {article['title']}\nSnippet: {article['snippet']}\nSource: {article['source']}\n")
        return "\n".join(formatted)
    
    def _parse_llm_response(self, response: str) -> List[int]:
        """Parse LLM response to extract relevant article IDs"""
        response = response.strip().lower()
        
        if "none" in response or not response:
            return []
        
        # Extract numbers from response
        import re
        numbers = re.findall(r'\d+', response)
        return [int(n) for n in numbers]
    
    def _simple_keyword_match(self, article: Dict, topic: str) -> bool:
        """Simple fallback keyword matching"""
        topic_words = [w.lower() for w in topic.split() if len(w) > 3]
        text = f"{article.get('title', '')} {article.get('snippet', '')}".lower()
        return any(word in text for word in topic_words)
    
    def _extract_topic_entities(self, topic: str) -> List[List[str]]:
        """Extract key entities and concepts from topic for flexible matching"""
        words = topic.split()
        entity_groups = []
        
        # Individual significant words (length > 3)
        significant_words = [w for w in words if len(w) > 3]
        for word in significant_words:
            entity_groups.append([word])
        
        # Common variations and synonyms
        variations = []
        for word in words:
            if len(word) > 3:
                # Add common variations
                variations.extend([
                    word,
                    word + 's',  # plural
                    word[:-1] if word.endswith('s') else word,  # singular
                ])
        
        # Add word combinations (for multi-word entities)
        if len(significant_words) >= 2:
            # Two-word combinations
            for i in range(len(significant_words) - 1):
                combo = f"{significant_words[i]}-{significant_words[i+1]}"
                entity_groups.append([combo])
                # Reverse order too
                reverse_combo = f"{significant_words[i+1]}-{significant_words[i]}"
                entity_groups.append([reverse_combo])
        
        # Generic related terms based on context
        context_terms = []
        if any(word in topic.lower() for word in ['summit', 'meeting', 'talks']):
            context_terms.extend(['summit', 'meeting', 'talks', 'conference'])
        if any(word in topic.lower() for word in ['election', 'vote']):
            context_terms.extend(['election', 'vote', 'campaign', 'ballot'])
        if any(word in topic.lower() for word in ['climate', 'environment']):
            context_terms.extend(['climate', 'environment', 'warming', 'cop'])
        
        for term in context_terms:
            entity_groups.append([term])
        
        return entity_groups
    
    def _remove_duplicates(self, articles: List[Dict]) -> List[Dict]:
        """Remove duplicate articles based on title similarity"""
        unique_articles = []
        seen_titles = set()
        
        for article in articles:
            title_key = article.get('title', '').lower()[:50]
            if title_key not in seen_titles and title_key.strip():
                seen_titles.add(title_key)
                unique_articles.append(article)
        
        return unique_articles
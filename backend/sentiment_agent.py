from langchain_anthropic import ChatAnthropic
from typing import Dict, Any, List
import time
import logging
from time import sleep

from tools.reddit_search_tool import RedditSearchTool
from tools.news_search_tool import NewsSearchTool
from tools.country_identification_tool import CountryIdentificationTool
from tools.sentiment_analysis_tool import SentimentAnalysisTool
from tools.result_synthesis_tool import ResultSynthesisTool
from config import Config

logger = logging.getLogger(__name__)

class SentimentAnalysisAgent:
    def __init__(self):
        logger.info("=== AGENT INIT START ===")
        self.llm = ChatAnthropic(
            model="claude-3-5-sonnet-20241022"
        )
        self.reasoning_log = []
        self.tools_executed = []
        logger.info("=== AGENT INIT COMPLETE ===")
    
    def analyze(self, topic: str, preferences: Dict = None) -> Dict[str, Any]:
        logger.info("=== AGENT ANALYZE START ===")
        start_time = time.time()
        self.reasoning_log = []
        self.tools_executed = []
        
        logger.info(f"Input topic: {topic}")
        logger.info(f"Input preferences: {preferences}")
        
        if not preferences:
            preferences = {}
            logger.info("Using default preferences")
        
        try:
            logger.info(f"Starting analysis for topic: {topic}")
            self.log_reasoning(f"Starting analysis for topic: '{topic}'")
            
            # Step 1: Use default countries for speed
            countries = ["US", "UK", "IN"]
            logger.info(f"Using countries: {countries}")
            
            # Step 2: Gather Reddit data
            reddit_results = None
            if preferences.get("include_reddit", True):
                logger.info("Starting Reddit search...")
                try:
                    reddit_tool = RedditSearchTool()
                    reddit_results = reddit_tool.execute(topic=topic, max_posts=Config.MAX_REDDIT_POSTS)
                    self.log_tool_execution("reddit_search", reddit_results, "Gather public opinion from Reddit")
                    
                    if reddit_results.get("success"):
                        logger.info(f"Retrieved {reddit_results.get('total_posts', 0)} Reddit posts")
                    else:
                        logger.warning("Reddit search failed")
                except Exception as e:
                    logger.error(f"Reddit search failed: {e}")
                    reddit_results = {"success": False, "error": str(e)}
            
            # Step 3: Gather news data
            news_results = None
            if preferences.get("include_news", True):
                logger.info("Starting news search...")
                try:
                    news_tool = NewsSearchTool()
                    news_results = news_tool.execute(topic=topic, countries=countries, max_sources=5)
                    self.log_tool_execution("news_search", news_results, "Gather media coverage")
                    
                    if news_results.get("success"):
                        logger.info(f"Retrieved {len(news_results.get('articles', []))} news articles")
                    else:
                        logger.warning("News search failed")
                except Exception as e:
                    logger.error(f"News search failed: {e}")
                    news_results = {"success": False, "error": str(e)}
            
            # Step 4: Analyze sentiment
            logger.info("Starting sentiment analysis...")
            sentiment_tool = SentimentAnalysisTool()
            final_results = {"reddit_sentiment": None, "news_sentiment": None}
            
            if reddit_results and reddit_results.get("success"):
                try:
                    reddit_texts = [post["title"] + " " + post["text"] for post in reddit_results["posts"]]
                    reddit_sentiment = sentiment_tool.execute(texts=reddit_texts, source_type="reddit", context=topic)
                    final_results["reddit_sentiment"] = reddit_sentiment
                    self.log_tool_execution("analyze_sentiment", reddit_sentiment, "Analyze Reddit sentiment")
                    sleep(2)
                except Exception as e:
                    logger.error(f"Reddit sentiment analysis failed: {e}")
            
            if news_results and news_results.get("success"):
                try:
                    news_texts = [article["title"] + " " + article["snippet"] for article in news_results["articles"]]
                    news_sentiment = sentiment_tool.execute(texts=news_texts, source_type="news", context=topic)
                    final_results["news_sentiment"] = news_sentiment
                    self.log_tool_execution("analyze_sentiment", news_sentiment, "Analyze news sentiment")
                    sleep(2)
                except Exception as e:
                    logger.error(f"News sentiment analysis failed: {e}")
            
            # Step 5: Synthesize results
            logger.info("Synthesizing results...")
            try:
                synthesis_tool = ResultSynthesisTool()
                comparative_analysis = synthesis_tool.execute(
                    reddit_results=final_results["reddit_sentiment"],
                    news_results=final_results["news_sentiment"],
                    context=topic
                )
                self.log_tool_execution("synthesize_results", comparative_analysis, "Generate comparative insights")
            except Exception as e:
                logger.error(f"Synthesis failed: {e}")
                comparative_analysis = {"success": False, "error": str(e)}
            
            execution_time = time.time() - start_time
            confidence_score = self.calculate_confidence(final_results)
            logger.info(f"Analysis completed in {execution_time:.1f}s")
            
            # Extract detailed source information with sentiment and bias
            reddit_analysis = None
            if final_results.get("reddit_sentiment") and final_results["reddit_sentiment"].get("success"):
                reddit_analysis = {
                    "platform": "Reddit",
                    "sentiment_breakdown": final_results["reddit_sentiment"].get("sentiments", []),
                    "statistics": {
                        "total_posts_analyzed": final_results["reddit_sentiment"].get("texts_analyzed", 0),
                        "subreddits_found": self._extract_subreddits_from_results(reddit_results),
                        "engagement_metrics": self._extract_reddit_engagement(reddit_results)
                    },
                    "source_details": self._extract_reddit_source_details(reddit_results),
                    "bias_assessment": "Community-driven, varies by subreddit",
                    "data_quality": "High engagement, diverse opinions"
                }
            
            news_analysis = None
            if final_results.get("news_sentiment") and final_results["news_sentiment"].get("success"):
                news_analysis = {
                    "platform": "News Media",
                    "sentiment_breakdown": final_results["news_sentiment"].get("sentiments", []),
                    "statistics": {
                        "total_articles_analyzed": final_results["news_sentiment"].get("texts_analyzed", 0),
                        "news_sources_found": self._extract_news_sources_from_results(news_results),
                        "coverage_metrics": self._extract_news_coverage(news_results)
                    },
                    "source_details": self._extract_news_source_details(news_results),
                    "bias_assessment": self._assess_news_bias(news_results),
                    "data_quality": "Professional journalism, editorial standards"
                }
            
            return {
                "success": True,
                "data": {
                    "analysis_id": f"analysis_{int(time.time())}",
                    "topic": topic,
                    "execution_time": execution_time,
                    "results": {
                        "reddit_analysis": reddit_analysis,
                        "news_analysis": news_analysis,
                        "comparative_analysis": comparative_analysis.get("comparative_insights", {}),
                        "summary": {
                            "total_sources_analyzed": (
                                (reddit_analysis.get("posts_analyzed", 0) if reddit_analysis else 0) +
                                (news_analysis.get("articles_analyzed", 0) if news_analysis else 0)
                            ),
                            "data_sources": [
                                "Reddit" if reddit_analysis else None,
                                "News Media" if news_analysis else None
                            ]
                        }
                    },
                    "metadata": {
                        "model_used": "claude-3-5-sonnet",
                        "confidence_score": confidence_score,
                        "countries_analyzed": countries,
                        "limitations_noted": self.get_limitations(),
                        "recommendations": comparative_analysis.get("recommendations", [])
                    }
                }
            }
            
        except Exception as e:
            logger.error(f"=== AGENT EXECUTION FAILED ===")
            logger.error(f"Exception type: {type(e).__name__}")
            logger.error(f"Exception message: {str(e)}")
            import traceback
            logger.error(f"Traceback: {traceback.format_exc()}")
            return {
                "success": False,
                "error": {
                    "code": "AGENT_EXECUTION_ERROR",
                    "message": str(e),
                    "agent_reasoning": self.reasoning_log
                }
            }
    
    def log_reasoning(self, reasoning: str):
        self.reasoning_log.append(reasoning)
        logger.info(f"Agent reasoning: {reasoning}")
    
    def log_tool_execution(self, tool_name: str, result: Dict, purpose: str):
        execution_log = {
            "tool_name": tool_name,
            "purpose": purpose,
            "success": result.get("success", False),
            "execution_time": 0.0  # Simplified for now
        }
        self.tools_executed.append(execution_log)
    
    def calculate_confidence(self, results: Dict) -> float:
        # Simple confidence calculation based on available data
        confidence = 0.5
        if results.get("reddit_sentiment"):
            confidence += 0.2
        if results.get("news_sentiment"):
            confidence += 0.3
        return min(confidence, 1.0)
    
    def get_limitations(self) -> List[str]:
        limitations = []
        if not any(tool["success"] for tool in self.tools_executed):
            limitations.append("Limited data available due to tool failures")
        return limitations
    
    def _extract_subreddits_from_results(self, reddit_results):
        """Extract subreddit names from Reddit results"""
        if not reddit_results or not reddit_results.get("success"):
            return []
        
        subreddits = set()
        for post in reddit_results.get("posts", []):
            if "subreddit" in post:
                subreddits.add(post["subreddit"])
        return list(subreddits)
    
    def _extract_reddit_engagement(self, reddit_results):
        """Extract engagement metrics from Reddit results"""
        if not reddit_results or not reddit_results.get("success"):
            return {}
        
        posts = reddit_results.get("posts", [])
        total_upvotes = sum(post.get("upvotes", 0) for post in posts)
        total_comments = sum(post.get("num_comments", 0) for post in posts)
        
        return {
            "total_upvotes": total_upvotes,
            "total_comments": total_comments,
            "avg_upvotes_per_post": round(total_upvotes / len(posts), 1) if posts else 0,
            "avg_comments_per_post": round(total_comments / len(posts), 1) if posts else 0
        }
    
    def _extract_reddit_source_details(self, reddit_results):
        """Extract detailed Reddit source information"""
        if not reddit_results or not reddit_results.get("success"):
            return []
        
        source_details = []
        for post in reddit_results.get("posts", [])[:10]:  # Top 10 posts
            source_details.append({
                "title": post.get("title", "N/A")[:100] + "..." if len(post.get("title", "")) > 100 else post.get("title", "N/A"),
                "subreddit": post.get("subreddit", "N/A"),
                "upvotes": post.get("upvotes", 0),
                "comments": post.get("num_comments", 0),
                "url": post.get("url", "N/A")
            })
        return source_details
    
    def _extract_news_sources_from_results(self, news_results):
        """Extract news source names from results"""
        if not news_results or not news_results.get("success"):
            return []
        
        sources = set()
        for article in news_results.get("articles", []):
            if "source" in article:
                sources.add(article["source"])
        return list(sources)
    
    def _extract_news_coverage(self, news_results):
        """Extract news coverage metrics"""
        if not news_results or not news_results.get("success"):
            return {}
        
        articles = news_results.get("articles", [])
        sources = self._extract_news_sources_from_results(news_results)
        
        return {
            "unique_sources": len(sources),
            "total_articles": len(articles),
            "articles_per_source": round(len(articles) / len(sources), 1) if sources else 0,
            "coverage_countries": list(set(article.get("country", "Unknown") for article in articles))
        }
    
    def _extract_news_source_details(self, news_results):
        """Extract detailed news source information"""
        if not news_results or not news_results.get("success"):
            return []
        
        source_details = []
        for article in news_results.get("articles", []):
            source_details.append({
                "title": article.get("title", "N/A")[:100] + "..." if len(article.get("title", "")) > 100 else article.get("title", "N/A"),
                "source": article.get("source", "N/A"),
                "url": article.get("url", "N/A"),
                "published_date": article.get("published_date", "N/A"),
                "country": article.get("country", "N/A"),
                "snippet": article.get("snippet", "N/A")[:150] + "..." if len(article.get("snippet", "")) > 150 else article.get("snippet", "N/A")
            })
        return source_details
    
    def _assess_news_bias(self, news_results):
        """Assess potential bias in news sources"""
        if not news_results or not news_results.get("success"):
            return "Unable to assess"
        
        sources = self._extract_news_sources_from_results(news_results)
        
        # Simple bias assessment based on known source characteristics
        bias_notes = []
        if len(sources) == 1:
            bias_notes.append("Single source - potential bias risk")
        elif len(sources) >= 3:
            bias_notes.append("Multiple sources - reduced bias risk")
        
        return "; ".join(bias_notes) if bias_notes else "Balanced coverage from multiple sources"
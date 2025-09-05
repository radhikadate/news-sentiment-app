import praw
from typing import Dict, Any, List
from .base_tool import SentimentTool
from config import Config

class RedditSearchTool(SentimentTool):
    name: str = "reddit_search"
    description: str = """
    Search Reddit discussions about a topic from relevant subreddits.
    Use when you need public opinion and discussion data.
    Input: {"topic": "news topic", "max_posts": 100}
    """
    
    def setup_clients(self):
        pass  # Reddit client created in execute method
    
    def execute(self, topic: str, max_posts: int = 100) -> Dict[str, Any]:
        # Create Reddit client inside execute method
        config = Config()
        reddit = praw.Reddit(
            client_id=config.REDDIT_CLIENT_ID,
            client_secret=config.REDDIT_CLIENT_SECRET,
            user_agent=config.REDDIT_USER_AGENT
        )
        target_subreddits = ['news', 'politics', 'worldnews', 'discussion']
        posts_data = []
        
        for subreddit_name in target_subreddits:
            try:
                subreddit = reddit.subreddit(subreddit_name)
                posts = subreddit.search(topic, limit=max_posts//len(target_subreddits))
                
                for post in posts:
                    posts_data.append({
                        "title": post.title,
                        "text": post.selftext,
                        "score": post.score,
                        "num_comments": post.num_comments,
                        "subreddit": subreddit_name,
                        "created_utc": post.created_utc
                    })
            except Exception as e:
                continue
        
        return {
            "success": True,
            "posts": posts_data,
            "total_posts": len(posts_data),
            "subreddits_searched": target_subreddits,
            "topic": topic
        }
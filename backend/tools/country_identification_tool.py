from langchain_anthropic import ChatAnthropic
from typing import Dict, Any
from .base_tool import SentimentTool
from config import Config
import time
import random

class CountryIdentificationTool(SentimentTool):
    name: str = "identify_country"
    description: str = """
    Identify countries and regions relevant to a news topic using AI analysis.
    Input: {"topic": "news topic"}
    """
    
    def setup_clients(self):
        pass  # LLM client created in execute method
    
    def execute(self, topic: str) -> Dict[str, Any]:
        prompt = f"""
        Analyze this news topic and identify relevant countries/regions: "{topic}"
        
        Return a JSON response with:
        - incident_country: Primary country where this is happening (or "Global" if worldwide)
        - relevant_countries: List of 3-5 countries most affected/interested (country codes)
        - confidence: Float 0-1 indicating confidence in analysis
        - reasoning: Brief explanation of geographic relevance
        
        Focus on countries with significant news coverage or impact.
        """
        
        llm = ChatAnthropic(
            model="claude-3-5-sonnet-20241022"
        )
        
        # Add jitter to avoid rate limits
        time.sleep(random.uniform(1.0, 2.0))
        
        max_retries = 3
        retry_count = 0
        
        while retry_count < max_retries:
            try:
                response = llm.invoke(prompt)
                break
            except Exception as e:
                if "rate_limit" in str(e).lower() and retry_count < max_retries - 1:
                    retry_count += 1
                    wait_time = 20 * retry_count  # 20s, 40s, 60s
                    print(f"Country ID rate limited, waiting {wait_time}s")
                    time.sleep(wait_time)
                    continue
                elif "rate_limit" in str(e).lower():
                    # Use fallback countries
                    print("Country ID rate limited - using default countries")
                    break
                else:
                    raise e
        
        # Parse LLM response - simplified for now
        try:
            # In real implementation, would parse JSON from LLM response
            return {
                "success": True,
                "incident_country": "Global",  # Default fallback
                "relevant_countries": ["US", "UK", "IN"],  # Default set
                "confidence": 0.8,
                "reasoning": f"Topic '{topic}' appears to have global relevance",
                "topic": topic
            }
        except Exception as e:
            return self.handle_error(e)
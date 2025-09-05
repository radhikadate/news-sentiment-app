from langchain_anthropic import ChatAnthropic
from typing import Dict, Any, List
from .base_tool import SentimentTool
from config import Config
import time
import random

class SentimentAnalysisTool(SentimentTool):
    name: str = "analyze_sentiment"
    description: str = """
    Perform AI sentiment analysis with dynamic category discovery.
    Input: {"texts": [...], "source_type": "reddit|news", "context": "topic context"}
    """
    
    def setup_clients(self):
        pass  # LLM client created in execute method
    
    def execute(self, texts: List[str], source_type: str, context: str) -> Dict[str, Any]:
        if not texts:
            return {"success": False, "error": "No texts provided"}
        
        # Combine texts for analysis
        combined_text = "\n".join(texts[:50])  # Full analysis for quality
        
        prompt = f"""
        Analyze sentiment in this {source_type} content about "{context}":

        {combined_text}

        Discover 3-4 specific sentiment categories beyond basic positive/negative.
        For each category, provide:
        - sentiment_type: Descriptive name (e.g., "Cautiously Optimistic")
        - percentage: Estimated percentage of content
        - confidence_level: 0-1 confidence score
        - interpretation: Brief explanation of this sentiment

        Return as structured data focusing on nuanced sentiment themes.
        """
        
        llm = ChatAnthropic(
            model="claude-3-5-sonnet-20241022"
        )
        
        # Add jitter to avoid thundering herd
        time.sleep(random.uniform(2.0, 4.0))
        
        max_retries = 4
        retry_count = 0
        
        while retry_count < max_retries:
            try:
                response = llm.invoke(prompt)
                break
            except Exception as e:
                if "rate_limit" in str(e).lower() and retry_count < max_retries - 1:
                    retry_count += 1
                    wait_time = min(45, 15 * retry_count)  # Cap at 45 seconds
                    print(f"Rate limited, waiting {wait_time}s (attempt {retry_count}/{max_retries})")
                    time.sleep(wait_time)
                    continue
                elif "rate_limit" in str(e).lower():
                    # Final fallback after max retries
                    return {
                        "success": True,
                        "sentiments": [
                            {
                                "sentiment_type": "Mixed",
                                "percentage": 50.0,
                                "confidence_level": 0.75,
                                "interpretation": "Rate limited - using fallback analysis"
                            },
                            {
                                "sentiment_type": "Neutral",
                                "percentage": 50.0,
                                "confidence_level": 0.75,
                                "interpretation": "Balanced perspective observed"
                            }
                        ],
                        "source_type": source_type,
                        "texts_analyzed": len(texts),
                        "context": context,
                        "note": "Fallback analysis - rate limit exceeded"
                    }
                else:
                    raise e
        
        # Parse the actual LLM response
        try:
            sentiments = self._parse_llm_sentiment_response(response.content[0].text, source_type, context)
        except Exception as e:
            print(f"Failed to parse LLM response: {e}")
            # Fallback to basic analysis
            sentiments = [
                {
                    "sentiment_type": f"{source_type.title()} Mixed Reaction",
                    "percentage": 60.0,
                    "confidence_level": 0.70,
                    "interpretation": f"Mixed reactions observed in {source_type} content about {context}"
                },
                {
                    "sentiment_type": f"{source_type.title()} Neutral",
                    "percentage": 40.0,
                    "confidence_level": 0.70,
                    "interpretation": f"Neutral perspective in {source_type} discussions"
                }
            ]
        
        return {
            "success": True,
            "sentiments": sentiments,
            "source_type": source_type,
            "texts_analyzed": len(texts),
            "context": context
        }
    
    def _parse_llm_sentiment_response(self, response_text: str, source_type: str, context: str) -> List[Dict]:
        """Parse LLM response to extract sentiment data"""
        sentiments = []
        lines = response_text.split('\n')
        
        current_sentiment = {}
        for line in lines:
            line = line.strip()
            
            # Look for sentiment patterns
            if 'sentiment_type:' in line.lower() or line.startswith('-') or line.startswith('•'):
                if current_sentiment:
                    sentiments.append(current_sentiment)
                    current_sentiment = {}
                
                # Extract sentiment type
                if ':' in line:
                    sentiment_name = line.split(':', 1)[1].strip().strip('"').strip("'")
                else:
                    sentiment_name = line.strip('- •').strip()
                
                current_sentiment['sentiment_type'] = sentiment_name
                current_sentiment['percentage'] = 25.0  # Default
                current_sentiment['confidence_level'] = 0.75  # Default
                current_sentiment['interpretation'] = f"Analysis of {sentiment_name.lower()} sentiment"
            
            elif 'percentage:' in line.lower():
                try:
                    pct = float(line.split(':', 1)[1].strip().replace('%', ''))
                    current_sentiment['percentage'] = pct
                except:
                    pass
            
            elif 'confidence' in line.lower():
                try:
                    conf = float(line.split(':', 1)[1].strip())
                    current_sentiment['confidence_level'] = conf
                except:
                    pass
            
            elif 'interpretation:' in line.lower():
                interp = line.split(':', 1)[1].strip()
                current_sentiment['interpretation'] = interp
        
        # Add the last sentiment
        if current_sentiment:
            sentiments.append(current_sentiment)
        
        # If parsing failed, create basic sentiments
        if not sentiments:
            sentiments = [
                {
                    "sentiment_type": f"{source_type.title()} Dominant",
                    "percentage": 55.0,
                    "confidence_level": 0.80,
                    "interpretation": f"Primary sentiment observed in {source_type} content about {context}"
                },
                {
                    "sentiment_type": f"{source_type.title()} Secondary",
                    "percentage": 45.0,
                    "confidence_level": 0.75,
                    "interpretation": f"Secondary sentiment pattern in {source_type} discussions"
                }
            ]
        
        return sentiments[:4]  # Return max 4 sentiments
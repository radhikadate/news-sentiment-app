from langchain_anthropic import ChatAnthropic
from typing import Dict, Any
from .base_tool import SentimentTool
from config import Config

class ResultSynthesisTool(SentimentTool):
    name: str = "synthesize_results"
    description: str = """
    Combine analysis results and generate comparative insights.
    Input: {"reddit_results": {...}, "news_results": {...}, "context": "topic"}
    """
    
    def setup_clients(self):
        pass  # LLM client created in execute method
    
    def execute(self, reddit_results: Dict = None, news_results: Dict = None, context: str = "") -> Dict[str, Any]:
        try:
            # Use LLM to analyze the actual sentiment results
            llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
            
            # Prepare data for LLM analysis
            analysis_data = self._prepare_analysis_data(reddit_results, news_results, context)
            
            prompt = f"""Analyze these sentiment analysis results for the topic "{context}":

{analysis_data}

Provide a comparative analysis with:
1. Cross-source patterns (3-4 key observations)
2. Consensus themes (2-3 themes both sources agree on)
3. Divergent themes (2-3 areas where sources differ)
4. Confidence assessment
5. Key recommendations

Focus on the actual sentiment data provided, not generic observations."""
            
            response = llm.invoke(prompt)
            
            # Parse LLM response (simplified - in production would use structured output)
            insights = self._extract_insights_from_response(response.content[0].text)
            
            return {
                "success": True,
                "comparative_insights": insights,
                "key_themes": insights.get("consensus_themes", []) + insights.get("divergent_themes", []),
                "recommendations": insights.get("recommendations", []),
                "context": context
            }
            
        except Exception as e:
            # Fallback to basic analysis if LLM fails
            return self._fallback_analysis(reddit_results, news_results, context)
    
    def _prepare_analysis_data(self, reddit_results: Dict, news_results: Dict, context: str) -> str:
        """Prepare sentiment data for LLM analysis"""
        data_parts = []
        
        if reddit_results and reddit_results.get("success"):
            data_parts.append("REDDIT SENTIMENT:")
            for sentiment in reddit_results.get("sentiments", []):
                data_parts.append(f"- {sentiment['sentiment_type']}: {sentiment['percentage']}% ({sentiment['interpretation']})")
        
        if news_results and news_results.get("success"):
            data_parts.append("\nNEWS SENTIMENT:")
            for sentiment in news_results.get("sentiments", []):
                data_parts.append(f"- {sentiment['sentiment_type']}: {sentiment['percentage']}% ({sentiment['interpretation']})")
        
        return "\n".join(data_parts) if data_parts else "No sentiment data available"
    
    def _extract_insights_from_response(self, response_text: str) -> Dict:
        """Extract structured insights from LLM response"""
        # Simplified parsing - in production would use structured output
        lines = response_text.split('\n')
        
        insights = {
            "cross_source_patterns": [],
            "consensus_themes": [],
            "divergent_themes": [],
            "confidence_assessment": "Moderate confidence",
            "recommendations": []
        }
        
        current_section = None
        for line in lines:
            line = line.strip()
            if "cross-source" in line.lower() or "patterns" in line.lower():
                current_section = "cross_source_patterns"
            elif "consensus" in line.lower():
                current_section = "consensus_themes"
            elif "divergent" in line.lower():
                current_section = "divergent_themes"
            elif "recommendation" in line.lower():
                current_section = "recommendations"
            elif line.startswith("-") or line.startswith("•"):
                if current_section and current_section in insights:
                    insights[current_section].append(line[1:].strip())
        
        return insights
    
    def _fallback_analysis(self, reddit_results: Dict, news_results: Dict, context: str) -> Dict:
        """Fallback analysis when LLM fails"""
        insights = []
        consensus_themes = []
        divergent_themes = []
        
        # Basic analysis based on available data
        if reddit_results and news_results:
            insights.append(f"Analysis covers both social media and news perspectives on {context}")
            consensus_themes.append("Public interest in topic")
            divergent_themes.append("Perspective differences between platforms")
        elif reddit_results:
            insights.append(f"Analysis based on social media discussions about {context}")
            consensus_themes.append("Community engagement")
        elif news_results:
            insights.append(f"Analysis based on news coverage of {context}")
            consensus_themes.append("Media attention")
        
        return {
            "success": True,
            "comparative_insights": {
                "cross_source_patterns": insights,
                "consensus_themes": consensus_themes,
                "divergent_themes": divergent_themes,
                "confidence_assessment": "Limited confidence - fallback analysis",
                "data_quality_notes": "Basic analysis due to processing limitations"
            },
            "key_themes": consensus_themes + divergent_themes,
            "recommendations": [f"Further analysis recommended for {context}"],
            "context": context
        }
# News Sentiment App - Agentic Architecture

## Document Information
- **Version**: 2.0 (Agentic Redesign)
- **Last Updated**: [Current Date]
- **Architecture Pattern**: AI Agent with Tool-based Architecture
- **Agent Framework**: LangChain with Custom Tools
- **Deployment**: AWS Lambda + API Gateway + DynamoDB

---

## 1. Agentic Architecture Overview

### 1.1 Core Concept
```
User Input → AI Agent → Tool Selection & Execution → LLM Analysis → Structured Output
```

The system is redesigned as an **AI Agent** that:
- Receives user input (news topic)
- Autonomously decides which tools to use
- Executes tools based on context and requirements
- Analyzes results using LLM reasoning
- Provides comprehensive sentiment analysis output

### 1.2 Agent Capabilities
- **Autonomous Decision Making**: Agent decides which data sources to use
- **Dynamic Tool Selection**: Chooses appropriate tools based on topic context
- **Adaptive Analysis**: Adjusts analysis approach based on intermediate results
- **Error Recovery**: Handles failures and adapts strategy
- **Contextual Reasoning**: Uses LLM to understand and interpret results

---

## 2. Agent Architecture Components

### 2.1 Core Agent (SentimentAnalysisAgent)
**Purpose**: Central AI agent that orchestrates the entire analysis process

**Capabilities**:
- Topic analysis and context understanding
- Tool selection and execution planning
- Result synthesis and interpretation
- Error handling and recovery strategies

**Agent Configuration**:
```python
class SentimentAnalysisAgent:
    def __init__(self):
        self.llm = ChatAnthropic(model="claude-3-5-sonnet")
        self.tools = [
            TwitterSearchTool(),
            NewsSearchTool(),
            CountryIdentificationTool(),
            SentimentAnalysisTool(),
            ResultSynthesisTool()
        ]
        self.memory = ConversationBufferMemory()
        self.executor = AgentExecutor.from_agent_and_tools(
            agent=self.create_agent(),
            tools=self.tools,
            memory=self.memory,
            verbose=True
        )
```

**Agent Prompt Template**:
```
You are a sentiment analysis agent that analyzes public opinion on news topics across multiple sources.

Given a news topic, you should:
1. Understand the context and identify relevant countries/regions
2. Use available tools to gather data from Twitter and news sources
3. Analyze sentiment using AI capabilities
4. Synthesize results into a comprehensive report

Available Tools:
- twitter_search: Search and retrieve tweets about a topic
- news_search: Search news articles from specified countries/sources
- identify_country: Identify countries relevant to a news topic
- analyze_sentiment: Perform sentiment analysis on text content
- synthesize_results: Combine and format final results

Always explain your reasoning and adapt your approach based on intermediate results.
```

---

## 3. Agent Tools

### 3.1 TwitterSearchTool
**Purpose**: Autonomous Twitter data collection and preprocessing

```python
class TwitterSearchTool(BaseTool):
    name = "twitter_search"
    description = """
    Search and retrieve tweets about a specific topic.
    Input: {"topic": "news topic", "max_tweets": 1000}
    Output: {"tweets": [...], "metadata": {...}}
    """
    
    def _run(self, topic: str, max_tweets: int = 1000) -> Dict:
        # Twitter API integration with rate limiting
        # Returns structured tweet data for analysis
        pass
```

**Agent Usage**:
- Agent decides when Twitter data is relevant
- Automatically handles rate limiting
- Adapts tweet count based on availability

### 3.2 NewsSearchTool
**Purpose**: Intelligent news source discovery and content extraction

```python
class NewsSearchTool(BaseTool):
    name = "news_search"
    description = """
    Search and extract news articles from specified countries or globally.
    Input: {"topic": "news topic", "countries": ["US", "UK"], "max_sources": 10}
    Output: {"articles": [...], "sources": [...], "metadata": {...}}
    """
    
    def _run(self, topic: str, countries: List[str] = None, max_sources: int = 10) -> Dict:
        # Multi-method content extraction (scraping, RSS, APIs)
        # Intelligent source selection based on credibility
        # Handles paywalls and timeouts automatically
        pass
```

**Agent Usage**:
- Agent determines relevant countries based on topic
- Selects appropriate news sources dynamically
- Adapts to source availability and accessibility

### 3.3 CountryIdentificationTool
**Purpose**: AI-powered geographic context analysis

```python
class CountryIdentificationTool(BaseTool):
    name = "identify_country"
    description = """
    Identify countries and regions relevant to a news topic using AI analysis.
    Input: {"topic": "news topic"}
    Output: {"incident_country": "US", "relevant_countries": ["US", "UK", "CA"], "confidence": 0.95}
    """
    
    def _run(self, topic: str) -> Dict:
        # Uses LLM to analyze topic and identify geographic relevance
        # Returns primary incident country and related countries
        pass
```

**Agent Usage**:
- Agent uses this to understand geographic context
- Informs decisions about which news sources to query
- Helps prioritize analysis focus

### 3.4 SentimentAnalysisTool
**Purpose**: Advanced AI sentiment analysis with dynamic categorization

```python
class SentimentAnalysisTool(BaseTool):
    name = "analyze_sentiment"
    description = """
    Perform sentiment analysis on text content with dynamic sentiment discovery.
    Input: {"texts": [...], "source_type": "twitter|news", "context": "topic context"}
    Output: {"sentiments": [...], "confidence_scores": [...], "themes": [...]}
    """
    
    def _run(self, texts: List[str], source_type: str, context: str) -> Dict:
        # Uses Claude 3.5 Sonnet for sentiment analysis
        # Discovers dynamic sentiment categories beyond pos/neg/neutral
        # Applies confidence thresholds and uncertainty handling
        pass
```

**Agent Usage**:
- Agent applies this tool to different content types
- Adapts analysis approach based on source characteristics
- Integrates results across different data sources

### 3.5 ResultSynthesisTool
**Purpose**: Intelligent result aggregation and formatting

```python
class ResultSynthesisTool(BaseTool):
    name = "synthesize_results"
    description = """
    Combine and format analysis results from multiple sources into final output.
    Input: {"twitter_results": {...}, "news_results": {...}, "metadata": {...}}
    Output: {"final_analysis": {...}, "visualizations": {...}, "insights": [...]}
    """
    
    def _run(self, **results) -> Dict:
        # Combines results from all sources
        # Generates insights and comparisons
        # Formats for frontend consumption
        pass
```

**Agent Usage**:
- Agent uses this to create final comprehensive report
- Generates comparative insights across sources
- Formats results for optimal user experience

---

## 4. Agent Workflow

### 4.1 Autonomous Decision Flow
```
1. Receive User Input (news topic)
   ↓
2. Agent Analyzes Topic Context
   ↓
3. Agent Plans Tool Usage Strategy
   ↓
4. Execute Tools Based on Plan:
   - identify_country(topic)
   - twitter_search(topic) [if relevant]
   - news_search(topic, countries) [multiple calls]
   - analyze_sentiment(content) [for each source]
   ↓
5. Agent Evaluates Intermediate Results
   ↓
6. Agent Adapts Strategy if Needed
   ↓
7. synthesize_results(all_data)
   ↓
8. Return Comprehensive Analysis
```

### 4.2 Example Agent Reasoning
```
User Input: "Climate change summit 2024"

Agent Reasoning:
"I need to analyze sentiment about the climate change summit 2024. Let me start by understanding the geographic context."

Tool Call: identify_country("Climate change summit 2024")
Result: {"incident_country": "Global", "relevant_countries": ["US", "UK", "DE", "FR", "CN"]}

Agent Reasoning:
"This is a global event, so I should gather data from multiple sources. Let me start with Twitter for public opinion, then get news coverage from major countries."

Tool Call: twitter_search("Climate change summit 2024", max_tweets=1000)
Result: {"tweets": [...], "count": 850, "rate_limit_ok": true}

Agent Reasoning:
"Good, I got 850 tweets. Now let me get news coverage from the US, UK, Germany, France, and China to see different perspectives."

Tool Call: news_search("Climate change summit 2024", countries=["US", "UK", "DE", "FR", "CN"])
Result: {"articles": [...], "sources_accessed": 23, "countries_covered": 5}

Agent Reasoning:
"Excellent coverage. Now I'll analyze sentiment for each source type separately to understand different perspectives."

[Continues with sentiment analysis and synthesis...]
```

---

## 5. API Interface (Simplified)

### 5.1 Single Agent Endpoint
```
POST /api/agent/analyze
{
  "topic": "Climate change summit 2024",
  "user_preferences": {
    "country": "US",
    "include_twitter": true,
    "max_sources": 20
  }
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "analysis_id": "uuid",
    "topic": "Climate change summit 2024",
    "agent_reasoning": [
      "Identified this as a global climate event",
      "Retrieved 850 tweets and 23 news articles",
      "Found 4 distinct sentiment themes across sources"
    ],
    "results": {
      "twitter_sentiment": {
        "sentiments": [
          {"type": "Hopeful", "percentage": 35.2, "confidence": 89.5},
          {"type": "Concerned", "percentage": 28.7, "confidence": 91.2},
          {"type": "Skeptical", "percentage": 22.1, "confidence": 87.8},
          {"type": "Supportive", "percentage": 14.0, "confidence": 88.9}
        ],
        "tweets_analyzed": 850,
        "agent_insights": "Twitter shows mixed but generally engaged sentiment"
      },
      "news_sentiment": {
        "by_country": {
          "US": {"sentiments": [...], "sources": 6},
          "UK": {"sentiments": [...], "sources": 5},
          "DE": {"sentiments": [...], "sources": 4}
        },
        "agent_insights": "News coverage varies significantly by country"
      },
      "comparative_analysis": {
        "key_differences": [
          "Twitter more emotional, news more analytical",
          "US news more skeptical than European coverage"
        ],
        "consensus_themes": ["Urgency", "Economic Impact"],
        "divergent_themes": ["Policy Effectiveness", "International Cooperation"]
      }
    },
    "agent_metadata": {
      "tools_used": ["identify_country", "twitter_search", "news_search", "analyze_sentiment", "synthesize_results"],
      "execution_time": "45 seconds",
      "confidence_score": 0.91
    }
  }
}
```

---

## 6. Technical Implementation

### 6.1 Lambda Function Structure
```python
# main_handler.py
from langchain.agents import AgentExecutor
from langchain.chat_models import ChatAnthropic
from tools import TwitterSearchTool, NewsSearchTool, CountryIdentificationTool

def lambda_handler(event, context):
    # Initialize agent
    agent = SentimentAnalysisAgent()
    
    # Extract user input
    topic = event['body']['topic']
    preferences = event['body'].get('user_preferences', {})
    
    # Run agent
    result = agent.analyze(topic, preferences)
    
    return {
        'statusCode': 200,
        'body': json.dumps(result)
    }

class SentimentAnalysisAgent:
    def analyze(self, topic: str, preferences: dict) -> dict:
        # Agent execution with tool selection and reasoning
        prompt = f"""
        Analyze sentiment for the topic: {topic}
        User preferences: {preferences}
        
        Use your available tools to gather data and provide comprehensive analysis.
        Explain your reasoning at each step.
        """
        
        result = self.executor.run(prompt)
        return self.format_response(result)
```

### 6.2 Tool Implementation Pattern
```python
# tools/base_tool.py
from langchain.tools import BaseTool
from typing import Dict, Any

class SentimentTool(BaseTool):
    def __init__(self):
        super().__init__()
        self.setup_clients()
    
    def setup_clients(self):
        # Initialize API clients, databases, etc.
        pass
    
    def _run(self, **kwargs) -> Dict[str, Any]:
        # Tool-specific implementation
        pass
    
    def handle_errors(self, error):
        # Standardized error handling
        pass
```

---

## 7. Agent Advantages Over Workflow

### 7.1 Autonomous Decision Making
- **Workflow**: Fixed sequence of operations
- **Agent**: Adapts based on topic context and intermediate results

### 7.2 Dynamic Tool Usage
- **Workflow**: Always executes all modules
- **Agent**: Selects relevant tools based on analysis needs

### 7.3 Intelligent Error Recovery
- **Workflow**: Predefined error handling
- **Agent**: Reasons about failures and adapts strategy

### 7.4 Contextual Analysis
- **Workflow**: Separate analysis of each source
- **Agent**: Holistic understanding across all sources

### 7.5 Explainable Results
- **Workflow**: Black box processing
- **Agent**: Provides reasoning and decision explanations

---

## 8. Deployment Architecture

### 8.1 AWS Lambda Configuration
```yaml
Function: SentimentAnalysisAgent
Runtime: python3.9
Timeout: 900 seconds (15 minutes)
Memory: 2048 MB
Environment:
  - ANTHROPIC_API_KEY
  - TWITTER_API_KEY
  - LANGCHAIN_TRACING_V2=true
```

### 8.2 Dependencies
```
langchain>=0.1.0
langchain-anthropic>=0.1.0
langchain-community>=0.0.20
tweepy>=4.14.0
beautifulsoup4>=4.12.0
requests>=2.31.0
boto3>=1.34.0
```

---

## 9. Agent Performance Optimization

### 9.1 Tool Caching
- Cache country identification results
- Cache news source lists
- Cache sentiment model responses for similar content

### 9.2 Parallel Tool Execution
- Execute Twitter and news searches concurrently
- Parallel sentiment analysis for different content types
- Asynchronous tool calls where possible

### 9.3 Smart Rate Limiting
- Agent-aware rate limit management
- Adaptive retry strategies
- Graceful degradation when limits reached

---

## 10. Monitoring and Observability

### 10.1 Agent Tracing
- LangChain tracing for tool usage
- Decision point logging
- Performance metrics per tool

### 10.2 Agent Metrics
- Tool selection frequency
- Success rates by tool
- Agent reasoning quality scores
- User satisfaction with agent decisions

---

**Agentic Architecture Status**: Ready for Implementation  
**Key Benefits**: Autonomous, adaptive, explainable, and contextually aware sentiment analysis
# News Sentiment App - Agentic API Specification

## Document Information
- **Version**: 2.0 (Agentic Redesign)
- **Last Updated**: [Current Date]
- **API Type**: Single Agent Endpoint
- **Base URL**: `https://api.news-sentiment.com/v1`
- **Agent Framework**: LangChain with Claude 3.5 Sonnet

---

## 1. Agentic API Overview

### 1.1 Core Concept
The API is simplified to a **single agent endpoint** that:
- Receives user input (news topic + preferences)
- Invokes an AI agent that autonomously decides which tools to use
- Returns comprehensive analysis with agent reasoning

### 1.2 Key Differences from Workflow API
- **Single Endpoint**: No polling, no progress tracking
- **Agent Reasoning**: Includes explanation of agent decisions
- **Dynamic Analysis**: Agent adapts approach based on topic context
- **Tool Transparency**: Shows which tools the agent used and why

---

## 2. Core Agent Endpoint

### 2.1 POST /api/agent/analyze
**Purpose**: Invoke AI agent for comprehensive sentiment analysis

**Request Schema**:
```json
{
  "topic": "string (required, 1-500 characters)",
  "user_preferences": {
    "country": "string (optional, ISO country code)",
    "include_twitter": "boolean (optional, default: true)",
    "include_news": "boolean (optional, default: true)",
    "max_sources": "integer (optional, default: 20)",
    "confidence_threshold": "number (optional, 0.85-0.95, default: 0.87)"
  },
  "user_id": "string (optional, for personalization)"
}
```

**Request Example**:
```json
{
  "topic": "Climate change summit 2024",
  "user_preferences": {
    "country": "US",
    "include_twitter": true,
    "include_news": true,
    "max_sources": 15,
    "confidence_threshold": 0.90
  },
  "user_id": "user_12345"
}
```

**Response Schema**:
```json
{
  "success": true,
  "data": {
    "analysis_id": "string (UUID)",
    "topic": "string",
    "execution_time": "number (seconds)",
    "agent_reasoning": [
      "string (step-by-step agent decisions)"
    ],
    "tools_used": [
      {
        "tool_name": "string",
        "purpose": "string",
        "execution_time": "number",
        "success": "boolean"
      }
    ],
    "results": {
      "twitter_sentiment": {
        "status": "completed | failed | skipped",
        "agent_decision": "string (why agent included/excluded this)",
        "tweets_analyzed": "integer",
        "sentiments": [
          {
            "sentiment_type": "string (dynamic categories)",
            "percentage": "number",
            "confidence_level": "number",
            "sample_count": "integer",
            "representative_tweets": ["string"]
          }
        ],
        "agent_insights": "string (agent's interpretation)"
      },
      "news_sentiment": {
        "status": "completed | failed | skipped",
        "agent_decision": "string",
        "countries_analyzed": ["string"],
        "sources_analyzed": "integer",
        "by_country": {
          "country_code": {
            "country_name": "string",
            "sources_count": "integer",
            "sentiments": [
              {
                "sentiment_type": "string",
                "percentage": "number",
                "confidence_level": "number",
                "sample_count": "integer",
                "representative_articles": ["string"]
              }
            ]
          }
        },
        "agent_insights": "string"
      },
      "comparative_analysis": {
        "cross_source_insights": [
          "string (agent's comparative observations)"
        ],
        "consensus_themes": ["string"],
        "divergent_themes": ["string"],
        "confidence_assessment": "string",
        "data_quality_notes": "string"
      }
    },
    "agent_metadata": {
      "model_used": "claude-3-5-sonnet",
      "total_tokens": "integer",
      "confidence_score": "number (0-1)",
      "limitations_noted": ["string"],
      "recommendations": ["string"]
    }
  },
  "error": null,
  "timestamp": "string (ISO 8601)",
  "request_id": "string"
}
```

**HTTP Status Codes**:
- `200 OK`: Analysis completed successfully
- `400 Bad Request`: Invalid input parameters
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Agent execution failed

**Response Time**: 30-90 seconds (no polling needed)

---

## 3. Agent Reasoning Examples

### 3.1 Example Agent Decision Process
```json
{
  "agent_reasoning": [
    "Analyzing topic 'Climate change summit 2024' - identified as global environmental event",
    "Using country identification tool to determine relevant regions",
    "Identified primary countries: US, UK, Germany, France, China, India",
    "User preference includes Twitter, so executing Twitter search for public opinion",
    "Retrieved 847 tweets, sufficient sample size for analysis",
    "Executing news search for identified countries to get media perspectives",
    "Successfully accessed 18 news sources across 5 countries",
    "Applying sentiment analysis with 0.90 confidence threshold as requested",
    "Discovered 4 distinct sentiment themes beyond basic positive/negative",
    "Synthesizing results and generating comparative insights",
    "Analysis complete with high confidence (0.91) across all sources"
  ]
}
```

### 3.2 Tool Usage Transparency
```json
{
  "tools_used": [
    {
      "tool_name": "identify_country",
      "purpose": "Determine geographic relevance of the topic",
      "execution_time": 2.3,
      "success": true,
      "result_summary": "Identified 6 relevant countries for analysis"
    },
    {
      "tool_name": "twitter_search",
      "purpose": "Gather public opinion from Twitter",
      "execution_time": 12.7,
      "success": true,
      "result_summary": "Retrieved 847 tweets within rate limits"
    },
    {
      "tool_name": "news_search",
      "purpose": "Collect news articles from multiple countries",
      "execution_time": 28.4,
      "success": true,
      "result_summary": "Accessed 18 sources across 5 countries"
    },
    {
      "tool_name": "analyze_sentiment",
      "purpose": "Perform AI sentiment analysis on collected content",
      "execution_time": 15.2,
      "success": true,
      "result_summary": "Identified 4 sentiment themes with 91% avg confidence"
    },
    {
      "tool_name": "synthesize_results",
      "purpose": "Generate comparative insights and final analysis",
      "execution_time": 3.8,
      "success": true,
      "result_summary": "Created comprehensive analysis with cross-source insights"
    }
  ]
}
```

---

## 4. Error Handling

### 4.1 Agent Error Response Format
```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "AGENT_EXECUTION_ERROR",
    "message": "Agent encountered an error during analysis",
    "details": {
      "agent_state": "string (where agent failed)",
      "tools_attempted": ["string"],
      "partial_results": "object (if any)",
      "recovery_suggestions": ["string"]
    }
  },
  "timestamp": "string",
  "request_id": "string"
}
```

### 4.2 Common Agent Error Scenarios

#### 4.2.1 Tool Failure with Recovery
```json
{
  "agent_reasoning": [
    "Twitter tool failed due to rate limiting",
    "Adapting strategy to focus on news sources only",
    "Increasing news source coverage to compensate",
    "Successfully completed analysis with news data"
  ],
  "tools_used": [
    {
      "tool_name": "twitter_search",
      "success": false,
      "error": "Rate limit exceeded",
      "agent_adaptation": "Skipped Twitter, increased news coverage"
    }
  ]
}
```

#### 4.2.2 Partial Analysis Success
```json
{
  "results": {
    "twitter_sentiment": {
      "status": "failed",
      "agent_decision": "Twitter API unavailable, focused on news sources"
    },
    "news_sentiment": {
      "status": "completed",
      "agent_decision": "Compensated for Twitter failure with broader news coverage"
    }
  },
  "agent_metadata": {
    "limitations_noted": [
      "Twitter data unavailable due to API issues",
      "Analysis based on news sources only"
    ],
    "recommendations": [
      "Retry later for Twitter sentiment",
      "Results still comprehensive from news analysis"
    ]
  }
}
```

---

## 5. Configuration Endpoints (Simplified)

### 5.1 GET /api/agent/capabilities
**Purpose**: Get current agent capabilities and tool status

**Response**:
```json
{
  "success": true,
  "data": {
    "agent_version": "2.0",
    "model": "claude-3-5-sonnet",
    "available_tools": [
      {
        "name": "twitter_search",
        "status": "operational",
        "rate_limit_status": "45000/50000 remaining"
      },
      {
        "name": "news_search",
        "status": "operational",
        "sources_available": 150
      }
    ],
    "supported_countries": ["US", "UK", "CA", "AU", "DE", "FR"],
    "max_analysis_time": "90 seconds",
    "confidence_range": [0.85, 0.95]
  }
}
```

### 5.2 GET /api/agent/health
**Purpose**: Agent and tool health check

**Response**:
```json
{
  "success": true,
  "data": {
    "agent_status": "healthy",
    "model_status": "operational",
    "tools_status": {
      "twitter_search": "healthy",
      "news_search": "healthy",
      "sentiment_analysis": "healthy"
    },
    "last_successful_analysis": "2024-01-15T10:25:00Z",
    "average_response_time": "45.2 seconds"
  }
}
```

---

## 6. Frontend Integration

### 6.1 Simple React Integration
```javascript
// Single API call for complete analysis
const analyzeNews = async (topic, preferences) => {
  try {
    const response = await fetch('/api/agent/analyze', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, user_preferences: preferences })
    });
    
    const result = await response.json();
    
    if (result.success) {
      // Display complete results immediately
      displayResults(result.data);
      showAgentReasoning(result.data.agent_reasoning);
      showToolsUsed(result.data.tools_used);
    } else {
      handleError(result.error);
    }
  } catch (error) {
    handleNetworkError(error);
  }
};

// No polling needed - single response contains everything
```

### 6.2 Agent Reasoning Display Component
```javascript
const AgentReasoningComponent = ({ reasoning, toolsUsed }) => {
  return (
    <div className="agent-reasoning">
      <h3>How the AI Agent Analyzed This Topic</h3>
      <div className="reasoning-steps">
        {reasoning.map((step, index) => (
          <div key={index} className="reasoning-step">
            <span className="step-number">{index + 1}</span>
            <span className="step-text">{step}</span>
          </div>
        ))}
      </div>
      
      <h4>Tools Used</h4>
      <div className="tools-used">
        {toolsUsed.map((tool, index) => (
          <div key={index} className="tool-item">
            <strong>{tool.tool_name}</strong>: {tool.purpose}
            <span className="execution-time">({tool.execution_time}s)</span>
          </div>
        ))}
      </div>
    </div>
  );
};
```

---

## 7. Performance and Scalability

### 7.1 Agent Performance Targets
- **Response Time**: 30-90 seconds (complete analysis)
- **Concurrent Users**: 50 simultaneous agent executions
- **Success Rate**: >95% successful completions
- **Tool Reliability**: >98% individual tool success rate

### 7.2 Agent Optimization
- **Tool Caching**: Cache country identification and news source lists
- **Parallel Execution**: Run Twitter and news tools concurrently
- **Smart Timeouts**: Agent adapts timeouts based on tool performance
- **Graceful Degradation**: Agent continues with available tools if some fail

---

## 8. Security Considerations

### 8.1 Agent Security
- **Input Validation**: Sanitize all user inputs before agent processing
- **Tool Isolation**: Each tool runs in isolated environment
- **API Key Management**: Secure storage and rotation of external API keys
- **Rate Limiting**: Per-user limits on agent invocations

### 8.2 Response Security
- **Output Sanitization**: Clean all agent outputs before returning
- **Sensitive Data**: Agent never returns raw API keys or internal data
- **Error Information**: Limit error details to prevent information leakage

---

## 9. Monitoring and Analytics

### 9.1 Agent Metrics
- **Tool Usage Patterns**: Which tools are used most frequently
- **Decision Quality**: User feedback on agent reasoning
- **Performance Metrics**: Tool execution times and success rates
- **Error Patterns**: Common failure modes and recovery strategies

### 9.2 Agent Tracing
- **LangChain Tracing**: Full agent execution traces
- **Tool Performance**: Individual tool metrics and optimization opportunities
- **User Satisfaction**: Feedback on agent decisions and results quality

---

**Agentic API Status**: Ready for Implementation  
**Key Benefits**: Simplified integration, autonomous decision-making, transparent reasoning, adaptive analysis
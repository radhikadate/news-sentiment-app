# News Sentiment App - Agentic Domain Model

## Document Information
- **Version**: 2.0 (Agentic Redesign)
- **Last Updated**: [Current Date]
- **Architecture**: AI Agent with Tool-based Architecture
- **Agent Framework**: LangChain with Claude 3.5 Sonnet
- **Database**: DynamoDB (simplified)

---

## 1. Agentic Domain Model Overview

```mermaid
classDiagram
    class AgentAnalysis {
        +String analysis_id
        +String topic
        +AnalysisStatus status
        +DateTime created_at
        +DateTime completed_at
        +Float execution_time
        +UserPreferences user_preferences
        +List agent_reasoning
        +List tools_used
        +AgentAnalysisResults results
        +Float confidence_score
        +AgentError error_info
    }
    
    class ToolExecution {
        +String tool_name
        +String purpose
        +Float execution_time
        +Boolean success
        +Dict input_parameters
        +String output_summary
        +String error_message
        +String agent_adaptation
    }
    
    class AgentAnalysisResults {
        +String analysis_id
        +TwitterResults twitter_sentiment
        +NewsResults news_sentiment
        +ComparativeInsights comparative_analysis
        +List key_themes
        +List consensus_points
        +List divergent_perspectives
        +String data_quality_assessment
        +List limitations_noted
        +List recommendations
    }
    
    class TwitterResults {
        +String agent_decision
        +Int tweets_analyzed
        +List sentiments
        +List representative_tweets
        +String agent_insights
        +String data_quality_notes
    }
    
    class NewsResults {
        +String agent_decision
        +List countries_analyzed
        +Int sources_analyzed
        +Dict by_country
        +List cross_country_insights
        +String agent_insights
        +String source_reliability_notes
    }
    
    class ComparativeInsights {
        +List cross_source_patterns
        +String sentiment_alignment
        +List bias_detection
        +String reliability_assessment
        +List contextual_factors
    }
    
    class SentimentResult {
        +String sentiment_type
        +Float percentage
        +Float confidence_level
        +Int sample_count
        +String agent_interpretation
    }
    
    AgentAnalysis --> ToolExecution
    AgentAnalysis --> AgentAnalysisResults
    AgentAnalysisResults --> TwitterResults
    AgentAnalysisResults --> NewsResults
    AgentAnalysisResults --> ComparativeInsights
    TwitterResults --> SentimentResult
    NewsResults --> SentimentResult
```

## 2. Core Domain Entities (Agentic)

### 1.1 AgentAnalysis (Aggregate Root)
**Purpose**: Central entity representing an AI agent's autonomous analysis of a news topic

**Attributes**:
```python
class AgentAnalysis:
    analysis_id: str                    # UUID for unique identification
    topic: str                          # News topic to analyze
    status: AnalysisStatus             # PENDING → EXECUTING → COMPLETED/FAILED
    created_at: datetime               # Analysis initiation timestamp
    completed_at: Optional[datetime]   # Analysis completion timestamp
    execution_time: float              # Total agent execution time in seconds
    user_preferences: UserPreferences  # User-specified preferences
    agent_reasoning: List[str]         # Step-by-step agent decision log
    tools_used: List[ToolExecution]    # Tools selected and executed by agent
    results: AgentAnalysisResults      # Comprehensive analysis results
    confidence_score: float            # Agent's overall confidence (0.0-1.0)
    error_info: Optional[AgentError]   # Error details if analysis fails
```

**Business Rules**:
- Agent autonomously decides which tools to use based on topic context
- Status transitions: PENDING → EXECUTING → COMPLETED/FAILED (no progress tracking)
- Agent reasoning must be logged for transparency
- Results only available when status is COMPLETED
- Confidence score reflects agent's assessment of analysis quality

### 1.2 ToolExecution
**Purpose**: Records agent's tool selection and execution details

**Attributes**:
```python
class ToolExecution:
    tool_name: str                     # Name of tool executed (e.g., "twitter_search")
    purpose: str                       # Agent's reason for using this tool
    execution_time: float              # Time taken to execute tool (seconds)
    success: bool                      # Whether tool execution succeeded
    input_parameters: Dict[str, Any]   # Parameters passed to tool
    output_summary: str                # Summary of tool results
    error_message: Optional[str]       # Error details if tool failed
    agent_adaptation: Optional[str]    # How agent adapted to tool failure
```

**Business Rules**:
- Agent decides tool parameters based on context analysis
- Tool failures don't necessarily fail entire analysis
- Agent can adapt strategy based on tool results
- All tool executions are logged for transparency

### 1.3 AgentAnalysisResults
**Purpose**: Comprehensive results synthesized by the agent

**Attributes**:
```python
class AgentAnalysisResults:
    analysis_id: str                   # Reference to parent AgentAnalysis
    twitter_sentiment: Optional[TwitterResults]    # Twitter analysis (if agent used it)
    news_sentiment: Optional[NewsResults]          # News analysis (if agent used it)
    comparative_analysis: ComparativeInsights      # Agent's cross-source insights
    key_themes: List[str]              # Major themes identified by agent
    consensus_points: List[str]        # Areas of agreement across sources
    divergent_perspectives: List[str]  # Areas of disagreement
    data_quality_assessment: str       # Agent's assessment of data quality
    limitations_noted: List[str]       # Agent-identified limitations
    recommendations: List[str]         # Agent's recommendations for follow-up
```

**Business Rules**:
- Results structure adapts based on which tools agent used
- Agent provides comparative insights across all available sources
- Agent identifies both consensus and divergent themes
- Agent assesses and reports data quality limitations

---

## 2. Tool Result Entities

### 2.1 TwitterResults
**Purpose**: Results from agent's Twitter analysis tool (when used)

**Attributes**:
```python
class TwitterResults:
    agent_decision: str                # Why agent included/excluded Twitter
    tweets_analyzed: int               # Number of tweets processed
    sentiments: List[SentimentResult]  # Dynamic sentiment categories
    representative_tweets: List[str]   # Sample tweets for each sentiment
    agent_insights: str                # Agent's interpretation of Twitter data
    data_quality_notes: str           # Agent's assessment of Twitter data quality
```

**Business Rules**:
- Agent decides whether Twitter is relevant to the topic
- Agent adapts tweet analysis based on content quality
- Agent provides context and interpretation, not just raw data

### 2.2 NewsResults
**Purpose**: Results from agent's news analysis tool (when used)

**Attributes**:
```python
class NewsResults:
    agent_decision: str                # Why agent selected specific countries/sources
    countries_analyzed: List[str]      # Countries agent chose to analyze
    sources_analyzed: int              # Total news sources processed
    by_country: Dict[str, CountryNewsAnalysis]  # Results by country
    cross_country_insights: List[str]  # Agent's comparative observations
    agent_insights: str                # Agent's interpretation of news data
    source_reliability_notes: str      # Agent's assessment of source quality
```

**Business Rules**:
- Agent autonomously selects relevant countries based on topic
- Agent adapts source selection based on availability and quality
- Agent provides cross-country comparative analysis

### 2.3 CountryNewsAnalysis
**Purpose**: News analysis results for a specific country

**Attributes**:
```python
class CountryNewsAnalysis:
    country_name: str                  # Country analyzed
    sources_count: int                 # Number of sources accessed
    sentiments: List[SentimentResult]  # Sentiment distribution
    representative_articles: List[str] # Sample articles for each sentiment
    local_context_notes: str          # Agent's notes on local context
```

---

## 3. Value Objects (Mostly Unchanged)

### 3.1 SentimentResult
**Purpose**: Represents agent-discovered sentiment with confidence

**Attributes**:
```python
class SentimentResult:
    sentiment_type: str                # Agent-discovered sentiment label
    percentage: float                  # Percentage of content with this sentiment
    confidence_level: float            # AI confidence in classification (85-95%)
    sample_count: int                  # Number of items classified
    agent_interpretation: str          # Agent's explanation of this sentiment
```

**Enhanced for Agentic**:
- Agent provides interpretation of each sentiment category
- Agent discovers context-specific sentiment types
- Agent explains why certain sentiments are significant

### 3.2 UserPreferences (Enhanced)
**Purpose**: User preferences that guide agent decision-making

**Attributes**:
```python
class UserPreferences:
    user_id: Optional[str]             # User identifier (optional)
    country: Optional[str]             # User's preferred country
    include_twitter: bool              # Whether agent should consider Twitter
    include_news: bool                 # Whether agent should consider news
    max_sources: int                   # Maximum sources for agent to use
    confidence_threshold: float        # Minimum confidence level (0.85-0.95)
    analysis_depth: AnalysisDepth      # QUICK, STANDARD, COMPREHENSIVE
```

**Business Rules**:
- Agent considers preferences but can override if necessary
- Agent explains when it deviates from user preferences
- Preferences guide but don't constrain agent decision-making

### 3.3 ComparativeInsights
**Purpose**: Agent-generated insights comparing different sources

**Attributes**:
```python
class ComparativeInsights:
    cross_source_patterns: List[str]   # Patterns agent identified across sources
    sentiment_alignment: str           # How well sources align on sentiment
    bias_detection: List[str]          # Potential biases agent identified
    reliability_assessment: str        # Agent's overall data reliability assessment
    contextual_factors: List[str]      # Context factors affecting sentiment
```

---

## 4. Enumerations (Updated)

### 4.1 AnalysisStatus (Simplified)
```python
class AnalysisStatus(Enum):
    PENDING = "pending"                # Analysis queued, agent not started
    EXECUTING = "executing"            # Agent currently running analysis
    COMPLETED = "completed"            # Agent finished successfully
    FAILED = "failed"                  # Agent execution failed
    # Note: No PARTIAL status - agent handles failures internally
```

### 4.2 AnalysisDepth
```python
class AnalysisDepth(Enum):
    QUICK = "quick"                    # Fast analysis, fewer sources
    STANDARD = "standard"              # Balanced analysis (default)
    COMPREHENSIVE = "comprehensive"    # Deep analysis, more sources
```

### 4.3 AgentErrorCode
```python
class AgentErrorCode(Enum):
    # Agent Execution Errors
    AGENT_INITIALIZATION_FAILED = "AGENT_INITIALIZATION_FAILED"
    TOOL_LOADING_FAILED = "TOOL_LOADING_FAILED"
    AGENT_REASONING_ERROR = "AGENT_REASONING_ERROR"
    
    # Tool Execution Errors
    ALL_TOOLS_FAILED = "ALL_TOOLS_FAILED"
    CRITICAL_TOOL_FAILED = "CRITICAL_TOOL_FAILED"
    
    # External Service Errors
    CLAUDE_API_ERROR = "CLAUDE_API_ERROR"
    TWITTER_API_ERROR = "TWITTER_API_ERROR"
    
    # Input/Context Errors
    INVALID_TOPIC = "INVALID_TOPIC"
    INSUFFICIENT_CONTEXT = "INSUFFICIENT_CONTEXT"
```

---

## 5. Domain Services (Agentic)

### 5.1 AgentOrchestrationService
**Purpose**: Manages the AI agent lifecycle and execution

**Responsibilities**:
- Initialize agent with tools and context
- Execute agent with user input and preferences
- Monitor agent execution and handle failures
- Log agent reasoning and decision-making process
- Manage agent memory and context

**Key Methods**:
```python
def initialize_agent(tools: List[Tool]) -> SentimentAnalysisAgent
def execute_analysis(agent: SentimentAnalysisAgent, topic: str, preferences: UserPreferences) -> AgentAnalysis
def monitor_agent_execution(analysis_id: str) -> AgentExecutionStatus
def handle_agent_failure(analysis_id: str, error: Exception) -> AgentError
```

### 5.2 ToolRegistryService
**Purpose**: Manages available tools and their capabilities

**Responsibilities**:
- Register and configure agent tools
- Validate tool availability and health
- Provide tool metadata to agent for decision-making
- Handle tool failures and provide alternatives

**Key Methods**:
```python
def register_tool(tool: Tool) -> None
def get_available_tools() -> List[Tool]
def check_tool_health(tool_name: str) -> ToolHealthStatus
def get_tool_capabilities(tool_name: str) -> ToolCapabilities
```

### 5.3 AgentMemoryService
**Purpose**: Manages agent context and memory across execution

**Responsibilities**:
- Store agent reasoning and decision history
- Maintain context between tool executions
- Provide memory for agent learning and adaptation
- Clear memory after analysis completion

**Key Methods**:
```python
def store_reasoning_step(analysis_id: str, reasoning: str) -> None
def get_agent_context(analysis_id: str) -> AgentContext
def update_tool_execution_log(analysis_id: str, tool_execution: ToolExecution) -> None
def clear_agent_memory(analysis_id: str) -> None
```

---

## 6. Repository Interfaces (Simplified)

### 6.1 AgentAnalysisRepository
**Purpose**: Manages persistence of agent analysis data

**Methods**:
```python
def save_analysis(analysis: AgentAnalysis) -> None
def get_analysis(analysis_id: str) -> Optional[AgentAnalysis]
def update_analysis_status(analysis_id: str, status: AnalysisStatus) -> None
def save_analysis_results(analysis_id: str, results: AgentAnalysisResults) -> None
```

### 6.2 UserPreferencesRepository (Unchanged)
**Purpose**: Manages user preferences that guide agent decisions

---

## 7. Key Changes from Workflow Model

### 7.1 Removed Entities
- ❌ **AnalysisProgress**: No polling, agent executes in single response
- ❌ **TwitterSentimentAnalysis**: Merged into TwitterResults
- ❌ **NewsSentimentAnalysis**: Merged into NewsResults
- ❌ **NewsAnalysisType**: Agent decides dynamically

### 7.2 New Entities
- ✅ **AgentAnalysis**: Central aggregate root for agent execution
- ✅ **ToolExecution**: Records agent's tool selection and usage
- ✅ **ComparativeInsights**: Agent-generated cross-source insights
- ✅ **AgentAnalysisResults**: Comprehensive agent-synthesized results

### 7.3 Enhanced Entities
- 🔄 **UserPreferences**: Now guides agent decisions rather than fixed workflow
- 🔄 **SentimentResult**: Includes agent interpretation and context
- 🔄 **Error Handling**: Agent-specific error codes and recovery

---

## 8. Domain Model Validation (Agentic)

### 8.1 Agentic Requirements Compliance
✅ **Autonomous Decision Making**: AgentAnalysis tracks agent reasoning  
✅ **Tool Selection**: ToolExecution records agent's tool choices  
✅ **Adaptive Analysis**: Agent can modify strategy based on intermediate results  
✅ **Explainable AI**: Agent reasoning logged and returned to user  
✅ **Single Response**: No progress tracking, complete results in one response  

### 8.2 Business Value
- **Intelligence**: Agent makes context-aware decisions
- **Transparency**: Full visibility into agent reasoning
- **Adaptability**: Agent handles failures and adapts strategy
- **Efficiency**: Single execution model, no polling overhead
- **Quality**: Agent provides insights beyond raw data aggregation

---

**Agentic Domain Model Status**: Complete and optimized for AI agent architecture  
**Key Innovation**: Autonomous, explainable, adaptive sentiment analysis through intelligent agent orchestration
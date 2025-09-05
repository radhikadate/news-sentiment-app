# News Sentiment App - Component Architecture (Agentic)

## Document Information
- **Version**: 2.0 (Agentic Redesign)
- **Last Updated**: [Current Date]
- **Architecture Pattern**: AI Agent with Tool-based Architecture
- **Communication**: Single Agent API Endpoint
- **Deployment**: AWS Lambda + API Gateway + DynamoDB

---

## 1. Component Overview

### 1.1 Agentic Architecture Overview

```mermaid
graph TB
    subgraph "Frontend Layer (React)"
        A[TopicInputComponent]
        B[AgentReasoningComponent]
        C[TwitterSentimentComponent]
        D[NewsSentimentComponent]
        E[ComparativeInsightsComponent]
        F[DashboardComponent]
        G[ErrorHandlingComponent]
    end
    
    subgraph "API Gateway Layer"
        H[POST /api/agent/analyze]
        I[GET /api/agent/capabilities]
        J[GET /api/agent/health]
    end
    
    subgraph "AI Agent Layer (LangChain)"
        K[SentimentAnalysisAgent]
        
        subgraph "Agent Tools"
            L[TwitterSearchTool]
            M[NewsSearchTool]
            N[CountryIdentificationTool]
            O[SentimentAnalysisTool]
            P[ResultSynthesisTool]
        end
    end
    
    subgraph "Data Layer (DynamoDB)"
        Q[AgentAnalysisTable]
        R[UserPreferencesTable]
    end
    
    subgraph "External APIs"
        S[Twitter API]
        T[Anthropic Claude API]
        U[News Websites]
    end
    
    F --> H
    H --> K
    K --> L
    K --> M
    K --> N
    K --> O
    K --> P
    
    L --> S
    M --> U
    N --> T
    O --> T
    
    K --> Q
    K --> R
    
    K --> H
    H --> F
```

### 1.2 Agent Execution Flow

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant A as API Gateway
    participant AG as SentimentAnalysisAgent
    participant T1 as TwitterSearchTool
    participant T2 as NewsSearchTool
    participant T3 as SentimentAnalysisTool
    participant EXT as External APIs
    
    U->>F: Enter topic "Climate summit 2024"
    F->>A: POST /api/agent/analyze
    A->>AG: Initialize agent with topic
    
    AG->>AG: Analyze topic context
    AG->>AG: Plan tool usage strategy
    
    AG->>T1: Execute Twitter search
    T1->>EXT: Retrieve tweets
    EXT-->>T1: Tweet data
    T1-->>AG: Structured results
    
    AG->>T2: Execute News search
    T2->>EXT: Extract news content
    EXT-->>T2: News articles
    T2-->>AG: Structured results
    
    AG->>T3: Analyze sentiment
    T3->>EXT: Claude API call
    EXT-->>T3: Sentiment analysis
    T3-->>AG: Sentiment results
    
    AG->>AG: Synthesize results & generate insights
    AG-->>A: Complete analysis with reasoning
    A-->>F: Agent results + reasoning
    F-->>U: Display results & agent decisions
```

### 1.3 Agentic Component Categories
- **Frontend Components**: React-based UI components with agent reasoning display
- **Agent API**: Single endpoint for agent interaction
- **AI Agent**: Central reasoning and orchestration agent (LangChain)
- **Agent Tools**: Specialized tools for data collection and analysis
- **Data Components**: DynamoDB tables for agent state and results
- **External APIs**: Twitter, Anthropic Claude, News websites

---

## 2. Frontend Components (React)

### 2.1 TopicInputComponent
**Purpose**: Handles news topic input and agent analysis initiation

**Responsibilities**:
- Render topic input form with validation
- Handle form submission to agent API
- Display validation errors and feedback
- Manage loading states during agent execution (30-90 seconds)

**Props Interface**:
```typescript
interface TopicInputProps {
  onAgentAnalysisStart: (topic: string, preferences: UserPreferences) => void;
  isAgentExecuting: boolean;
  error?: string;
}
```

**State Management**:
- Topic input value
- User preferences (country, analysis depth)
- Validation errors
- Agent execution loading state

**Dependencies**:
- AgentApiClient for single agent endpoint
- ValidationService for input validation

### 2.2 AgentReasoningComponent
**Purpose**: Displays AI agent's decision-making process and reasoning

**Responsibilities**:
- Show step-by-step agent reasoning
- Display tools used by agent and why
- Show agent adaptations and strategy changes
- Provide expandable details for each decision

**Props Interface**:
```typescript
interface AgentReasoningProps {
  reasoning: string[];
  toolsUsed: ToolExecution[];
  executionTime: number;
  confidenceScore: number;
}
```

**State Management**:
- Expanded/collapsed reasoning steps
- Tool detail visibility
- Interactive exploration state

**Dependencies**:
- No external dependencies (pure display component)

### 2.3 TwitterSentimentComponent
**Purpose**: Displays agent's Twitter sentiment analysis results (when agent includes Twitter)

**Responsibilities**:
- Render bar chart for Twitter sentiment data
- Display agent's decision reasoning for including/excluding Twitter
- Show agent insights and interpretation
- Display representative tweets selected by agent

**Props Interface**:
```typescript
interface TwitterSentimentProps {
  data: TwitterResults;
  agentDecision: string;
  agentInsights: string;
  chartConfig: ChartConfiguration;
}
```

**State Management**:
- Chart rendering state
- Agent insight visibility
- Representative content display

**Dependencies**:
- ChartLibrary (Chart.js or similar)
- No retry functionality (agent handles failures internally)

### 2.4 NewsSentimentComponent
**Purpose**: Displays agent's news sentiment analysis results with country breakdown

**Responsibilities**:
- Render charts for news sentiment by country
- Display agent's source selection reasoning
- Show cross-country comparative insights
- Display agent's data quality assessment

**Props Interface**:
```typescript
interface NewsSentimentProps {
  data: NewsResults;
  agentDecision: string;
  crossCountryInsights: string[];
  chartConfig: ChartConfiguration;
}
```

**State Management**:
- Multi-country chart rendering
- Agent insight expansion
- Comparative view toggles

**Dependencies**:
- ChartLibrary for visualization
- No retry functionality (agent handles internally)

### 2.5 DashboardComponent
**Purpose**: Main container component that displays agent analysis results with reasoning

**Responsibilities**:
- Display complete agent analysis results
- Show agent reasoning and decision transparency
- Handle responsive layout for different screen sizes
- Manage user preferences that guide agent decisions

**Props Interface**:
```typescript
interface DashboardProps {
  agentAnalysis: AgentAnalysisResults;
  userPreferences: UserPreferences;
}
```

**State Management**:
- Complete agent results
- User preferences
- Agent reasoning visibility
- Single loading state (agent execution)

**Dependencies**:
- AgentReasoningComponent
- TwitterSentimentComponent (conditional)
- NewsSentimentComponent (conditional)
- ComparativeInsightsComponent
- AgentApiClient

### 2.6 ComparativeInsightsComponent
**Purpose**: Displays agent's comparative analysis and cross-source insights

**Responsibilities**:
- Show agent's comparative observations across sources
- Display consensus themes and divergent perspectives
- Show agent's bias detection and reliability assessment
- Provide agent recommendations for follow-up

**Props Interface**:
```typescript
interface ComparativeInsightsProps {
  insights: ComparativeInsights;
  agentRecommendations: string[];
  confidenceAssessment: string;
}
```

**State Management**:
- Insight category expansion
- Recommendation visibility
- Interactive insight exploration

**Dependencies**:
- No external dependencies (pure display component)

### 2.7 ErrorHandlingComponent
**Purpose**: Displays agent execution errors and recovery information

**Responsibilities**:
- Display agent execution failures
- Show agent's error recovery attempts
- Provide retry functionality for complete agent re-execution
- Handle agent adaptation messages

**Props Interface**:
```typescript
interface ErrorHandlingProps {
  agentError: AgentError;
  onRetryAgent: () => void;
  agentAdaptations?: string[];
}
```

**State Management**:
- Error display state
- Agent retry tracking
- Adaptation message visibility

**Dependencies**:
- AgentApiClient for retry functionality

---

## 3. API Layer Components (AWS API Gateway)

### 3.1 AgentEndpoint
**Purpose**: Single REST API endpoint for AI agent interaction

**Endpoints**:
- `POST /api/agent/analyze` - Execute agent analysis (single endpoint)

**Integration**:
- Routes to SentimentAnalysisAgent Lambda function
- Handles CORS for React frontend
- Implements request/response validation
- Extended timeout for agent execution (90 seconds)

### 3.2 AgentCapabilitiesEndpoint
**Purpose**: API endpoints for agent status and capabilities

**Endpoints**:
- `GET /api/agent/capabilities` - Get agent tool status
- `GET /api/agent/health` - Agent health check

**Integration**:
- Routes to agent status Lambda functions
- Provides agent and tool availability information
- No user session management needed

### 3.3 UserPreferencesEndpoint (Optional)
**Purpose**: Lightweight user preferences for agent guidance

**Endpoints**:
- `GET /api/user/preferences/{userId}` - Get user preferences
- `PUT /api/user/preferences/{userId}` - Update preferences

**Integration**:
- Routes to preferences Lambda function
- Preferences guide agent decisions but don't constrain them
- Simplified preference model

---

## 4. Business Logic Components (AWS Lambda)

### 4.1 SentimentAnalysisAgent (Single Lambda Function)
**Purpose**: AI agent that autonomously performs sentiment analysis using LangChain

**Responsibilities**:
- Initialize LangChain agent with available tools
- Analyze user input topic and determine analysis strategy
- Execute selected tools based on agent decisions
- Synthesize results and generate comparative insights
- Log all reasoning and decision-making steps
- Handle tool failures with adaptive strategies

**Function Configuration**:
```yaml
Runtime: python3.9
Timeout: 900 seconds (15 minutes)
Memory: 2048 MB
Environment Variables:
  - ANTHROPIC_API_KEY
  - TWITTER_API_KEY
  - LANGCHAIN_TRACING_V2
  - DYNAMODB_TABLE_NAME
```

**Agent Tools**:
- TwitterSearchTool
- NewsSearchTool
- CountryIdentificationTool
- SentimentAnalysisTool
- ResultSynthesisTool

**Dependencies**:
- LangChain framework
- Claude 3.5 Sonnet (via Anthropic API)
- All agent tools
- DynamoDB for result storage (optional caching)

### 4.2 AgentHealthFunction (Optional)
**Purpose**: Monitors agent and tool health status

**Responsibilities**:
- Check agent initialization status
- Validate tool availability and health
- Monitor external API status (Twitter, Anthropic)
- Provide agent capability information

**Function Configuration**:
```yaml
Runtime: python3.9
Timeout: 30 seconds
Memory: 256 MB
Environment Variables:
  - ANTHROPIC_API_KEY
  - TWITTER_API_KEY
```

**Dependencies**:
- Agent tool health checks
- External API status checks

### 4.3 UserPreferencesFunction (Simplified)
**Purpose**: Lightweight user preferences management

**Responsibilities**:
- Store and retrieve user preferences
- Provide preferences to guide agent decisions
- Handle basic preference validation

**Function Configuration**:
```yaml
Runtime: python3.9
Timeout: 30 seconds
Memory: 256 MB
Environment Variables:
  - DYNAMODB_TABLE_NAME
```

**Dependencies**:
- DynamoDB client
- Basic preference validation

---

## 5. Data Components (DynamoDB)

### 5.1 AgentAnalysisTable (Simplified)
**Purpose**: Stores agent analysis results (optional caching)

**Table Schema**:
```yaml
TableName: agent-analysis-results
PartitionKey: analysis_id (String)
Attributes:
  - topic (String)
  - status (String)  # PENDING, EXECUTING, COMPLETED, FAILED
  - created_at (String)
  - completed_at (String)
  - execution_time (Number)
  - agent_reasoning (List)
  - tools_used (List)
  - results (Map)
  - confidence_score (Number)
  - error_info (Map)
```

**Access Patterns**:
- Store agent analysis results
- Optional caching for repeated queries
- Agent execution logging

### 5.2 UserPreferencesTable (Simplified)
**Purpose**: Lightweight user preferences for agent guidance

**Table Schema**:
```yaml
TableName: user-preferences
PartitionKey: user_id (String)
Attributes:
  - country (String)
  - include_twitter (Boolean)
  - include_news (Boolean)
  - max_sources (Number)
  - confidence_threshold (Number)
  - analysis_depth (String)
  - created_at (String)
  - updated_at (String)
```

**Access Patterns**:
- Get preferences to guide agent decisions
- Update user preferences
- Simple preference storage

---

## 6. Agent Tools (LangChain Tools)

### 6.1 TwitterSearchTool
**Purpose**: LangChain tool for Twitter data collection

**Responsibilities**:
- Implement LangChain BaseTool interface
- Search and retrieve tweets based on agent parameters
- Handle Twitter API rate limiting automatically
- Return structured data for agent analysis

**Tool Configuration**:
```python
name = "twitter_search"
description = "Search and retrieve tweets about a topic. Use when public opinion data needed."
```

### 6.2 NewsSearchTool
**Purpose**: LangChain tool for news content extraction

**Responsibilities**:
- Implement LangChain BaseTool interface
- Extract content from news websites using multiple methods
- Handle paywalls, timeouts, and access restrictions
- Return structured news content for agent analysis

**Tool Configuration**:
```python
name = "news_search"
description = "Search and extract news articles from specified countries. Use for media perspective analysis."
```

### 6.3 CountryIdentificationTool
**Purpose**: LangChain tool for geographic context analysis

**Responsibilities**:
- Implement LangChain BaseTool interface
- Use Claude API to identify relevant countries from topic
- Return geographic context for agent decision-making

**Tool Configuration**:
```python
name = "identify_country"
description = "Identify countries relevant to a news topic using AI analysis."
```

### 6.4 SentimentAnalysisTool
**Purpose**: LangChain tool for AI-powered sentiment analysis

**Responsibilities**:
- Implement LangChain BaseTool interface
- Use Claude 3.5 Sonnet for dynamic sentiment discovery
- Apply confidence thresholds and handle uncertainty
- Return structured sentiment results

**Tool Configuration**:
```python
name = "analyze_sentiment"
description = "Perform sentiment analysis on text content with dynamic category discovery."
```

### 6.5 ResultSynthesisTool
**Purpose**: LangChain tool for result aggregation and insight generation

**Responsibilities**:
- Implement LangChain BaseTool interface
- Combine results from multiple tools
- Generate comparative insights and recommendations
- Format results for frontend consumption

**Tool Configuration**:
```python
name = "synthesize_results"
description = "Combine analysis results and generate comparative insights."
```

---

## 7. Component Dependency Matrix (Agentic)

| Component | Dependencies | Dependents |
|-----------|-------------|------------|
| **Frontend Components** |
| TopicInputComponent | AgentApiClient, ValidationService | DashboardComponent |
| AgentReasoningComponent | - | DashboardComponent |
| TwitterSentimentComponent | ChartLibrary | DashboardComponent |
| NewsSentimentComponent | ChartLibrary | DashboardComponent |
| ComparativeInsightsComponent | - | DashboardComponent |
| DashboardComponent | All UI Components, AgentApiClient | App Root |
| ErrorHandlingComponent | AgentApiClient | All UI Components |
| **Lambda Functions** |
| SentimentAnalysisAgent | LangChain, All Agent Tools, DynamoDB | API Gateway |
| AgentHealthFunction | Agent Tools | API Gateway |
| UserPreferencesFunction | DynamoDB | API Gateway |
| **Agent Tools** |
| TwitterSearchTool | Twitter API | SentimentAnalysisAgent |
| NewsSearchTool | News Websites | SentimentAnalysisAgent |
| CountryIdentificationTool | Anthropic API | SentimentAnalysisAgent |
| SentimentAnalysisTool | Anthropic API | SentimentAnalysisAgent |
| ResultSynthesisTool | - | SentimentAnalysisAgent |
| **Data Components** |
| AgentAnalysisTable | - | SentimentAnalysisAgent |
| UserPreferencesTable | - | UserPreferencesFunction |

---

## 8. Component Communication Patterns (Agentic)

### 8.1 Frontend to Agent Communication
```
React Components → API Gateway → SentimentAnalysisAgent → Complete Results
```

**Pattern**: Single Request-Response
- Frontend makes single API call to agent endpoint
- Agent executes autonomously for 30-90 seconds
- Complete results returned in single response
- No polling required

### 8.2 Agent to Tools Communication
```
SentimentAnalysisAgent (LangChain)
    ├── Tool Selection → TwitterSearchTool
    ├── Tool Selection → NewsSearchTool
    ├── Tool Selection → CountryIdentificationTool
    ├── Tool Selection → SentimentAnalysisTool
    └── Tool Selection → ResultSynthesisTool
```

**Pattern**: Agent-Driven Tool Orchestration
- Agent autonomously decides which tools to use
- Tools execute based on agent parameters
- Agent adapts strategy based on tool results
- All tool usage logged for transparency

### 8.3 Tool to External API Integration
```
Agent Tools → Circuit Breaker → External APIs
           ↓
       Error Handling & Agent Adaptation
           ↓
       Agent Strategy Adjustment
```

**Pattern**: Agent-Aware Error Recovery
- Tools handle external API failures
- Agent receives failure information
- Agent adapts strategy and continues
- Agent explains adaptations to user

---

## 9. Component Deployment Architecture

### 9.1 AWS Lambda Deployment
```yaml
Functions:
  - AnalysisOrchestrationFunction
  - TwitterAnalysisFunction  
  - NewsAnalysisFunction
  - SentimentProcessingFunction
  - ProgressTrackingFunction
  - UserPreferencesFunction

Deployment:
  - Package: ZIP files with dependencies
  - Runtime: Python 3.9
  - VPC: None (public internet access needed)
  - IAM: Least privilege roles per function
```

### 9.2 React Frontend Deployment
```yaml
Hosting: AWS S3 + CloudFront
Build: Create React App production build
CDN: CloudFront for global distribution
Domain: Custom domain with SSL certificate
```

### 9.3 API Gateway Configuration
```yaml
Type: REST API
CORS: Enabled for React frontend domain
Throttling: 1000 requests/second
Caching: Disabled (real-time data)
Authentication: None (public API)
```

---

## 10. Component Scalability and Performance

### 10.1 Lambda Scaling
- **Concurrent Executions**: Up to 1000 (AWS default)
- **Auto Scaling**: Automatic based on request volume
- **Cold Start Mitigation**: Keep functions warm with scheduled invocations

### 10.2 DynamoDB Scaling
- **Read Capacity**: Auto-scaling from 5-40000 RCU
- **Write Capacity**: Auto-scaling from 5-40000 WCU
- **Global Tables**: Not required for Phase 1

### 10.3 Frontend Performance
- **Code Splitting**: Lazy loading for chart components
- **Caching**: Browser caching for static assets
- **CDN**: CloudFront for global content delivery

---

## 11. Component Security Considerations

### 11.1 Lambda Security
- **IAM Roles**: Least privilege access to DynamoDB and external APIs
- **Environment Variables**: Encrypted API keys and secrets
- **VPC**: Not required (no sensitive internal resources)

### 11.2 API Gateway Security
- **HTTPS**: Enforced for all API calls
- **CORS**: Restricted to frontend domain
- **Rate Limiting**: Per-IP throttling (future enhancement)

### 11.3 DynamoDB Security
- **Encryption**: At-rest encryption with AWS managed keys
- **Access Control**: IAM-based access from Lambda functions only
- **Backup**: Point-in-time recovery enabled

---

## 12. Component Architecture Validation (Agentic)

### 12.1 Agentic User Story Coverage
✅ **AG-001**: TopicInputComponent + SentimentAnalysisAgent  
✅ **AG-002**: TwitterSentimentComponent + TwitterSearchTool (agent-driven)  
✅ **AG-003**: NewsSentimentComponent + NewsSearchTool (agent-driven)  
✅ **AG-004**: SentimentAnalysisTool + dynamic sentiment discovery  
✅ **AG-005**: ComparativeInsightsComponent + ResultSynthesisTool  
✅ **AG-006**: DashboardComponent with agent reasoning display  
✅ **AG-007**: AgentReasoningComponent + decision transparency  
✅ **AG-008**: ErrorHandlingComponent + agent error recovery  
✅ **AG-009**: SentimentAnalysisAgent performance optimization  
✅ **AG-010**: Agent quality assurance and confidence scoring  
✅ **AG-011**: Secure agent execution environment  

### 12.2 Agentic Technical Requirements Compliance
✅ **AI Agent Architecture**: LangChain-based autonomous agent  
✅ **Single Response Model**: No polling, complete results in one call  
✅ **Tool-based Architecture**: Modular tools with standardized interfaces  
✅ **Decision Transparency**: Full agent reasoning logged and displayed  
✅ **Adaptive Analysis**: Agent adjusts strategy based on context and failures  
✅ **Claude 3.5 Sonnet**: Primary reasoning and analysis model  
✅ **50 Concurrent Users**: Single Lambda function with auto-scaling  

---

**Agentic Component Architecture Status**: Complete and optimized for AI agent execution  
**Key Innovation**: Autonomous, transparent, adaptive sentiment analysis through intelligent agent orchestration
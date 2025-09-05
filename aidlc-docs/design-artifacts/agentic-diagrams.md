# News Sentiment App - Agentic Architecture Diagrams

## Document Information
- **Version**: 1.0
- **Last Updated**: [Current Date]
- **Purpose**: Visual representation of agentic architecture using Mermaid diagrams

---

## 1. Agentic Domain Model Diagram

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
        +List~String~ agent_reasoning
        +List~ToolExecution~ tools_used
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
        +List~String~ key_themes
        +List~String~ consensus_points
        +List~String~ divergent_perspectives
        +String data_quality_assessment
        +List~String~ limitations_noted
        +List~String~ recommendations
    }

    class TwitterResults {
        +String agent_decision
        +Int tweets_analyzed
        +List~SentimentResult~ sentiments
        +List~String~ representative_tweets
        +String agent_insights
        +String data_quality_notes
    }

    class NewsResults {
        +String agent_decision
        +List~String~ countries_analyzed
        +Int sources_analyzed
        +Dict by_country
        +List~String~ cross_country_insights
        +String agent_insights
        +String source_reliability_notes
    }

    class ComparativeInsights {
        +List~String~ cross_source_patterns
        +String sentiment_alignment
        +List~String~ bias_detection
        +String reliability_assessment
        +List~String~ contextual_factors
    }

    class SentimentResult {
        +String sentiment_type
        +Float percentage
        +Float confidence_level
        +Int sample_count
        +String agent_interpretation
    }

    class UserPreferences {
        +String user_id
        +String country
        +Boolean include_twitter
        +Boolean include_news
        +Int max_sources
        +Float confidence_threshold
        +AnalysisDepth analysis_depth
    }

    AgentAnalysis --> ToolExecution
    AgentAnalysis --> AgentAnalysisResults
    AgentAnalysis --> UserPreferences
    AgentAnalysisResults --> TwitterResults
    AgentAnalysisResults --> NewsResults
    AgentAnalysisResults --> ComparativeInsights
    TwitterResults --> SentimentResult
    NewsResults --> SentimentResult
```

---

## 2. Agentic Component Architecture Diagram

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

    subgraph "AI Agent Layer (AWS Lambda)"
        K[SentimentAnalysisAgent]
        
        subgraph "Agent Tools (LangChain)"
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

    %% Frontend connections
    A --> H
    F --> A
    F --> B
    F --> C
    F --> D
    F --> E
    F --> G

    %% API Gateway connections
    H --> K
    I --> K
    J --> K

    %% Agent connections
    K --> L
    K --> M
    K --> N
    K --> O
    K --> P
    K --> Q
    K --> R

    %% Tool connections
    L --> S
    M --> U
    N --> T
    O --> T
    P --> T

    %% Styling
    classDef frontend fill:#e1f5fe
    classDef api fill:#f3e5f5
    classDef agent fill:#e8f5e8
    classDef tools fill:#fff3e0
    classDef data fill:#fce4ec
    classDef external fill:#f1f8e9

    class A,B,C,D,E,F,G frontend
    class H,I,J api
    class K agent
    class L,M,N,O,P tools
    class Q,R data
    class S,T,U external
```

---

## 3. Agent Execution Flow Diagram

```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant API Gateway
    participant Agent
    participant Tools
    participant External APIs

    User->>Frontend: Enter topic "Climate summit 2024"
    Frontend->>API Gateway: POST /api/agent/analyze
    API Gateway->>Agent: Initialize with topic + preferences
    
    Agent->>Agent: Analyze topic context
    Note over Agent: "Global environmental event detected"
    
    Agent->>Tools: identify_country(topic)
    Tools->>External APIs: Claude API call
    External APIs-->>Tools: Countries: [US, UK, DE, FR]
    Tools-->>Agent: Geographic context
    
    Agent->>Agent: Plan tool usage
    Note over Agent: "Need Twitter + News from 4 countries"
    
    par Twitter Analysis
        Agent->>Tools: twitter_search(topic, 1000)
        Tools->>External APIs: Twitter API
        External APIs-->>Tools: 847 tweets
        Tools-->>Agent: Tweet data
    and News Analysis
        Agent->>Tools: news_search(topic, countries)
        Tools->>External APIs: News websites
        External APIs-->>Tools: 18 articles
        Tools-->>Agent: News data
    end
    
    Agent->>Tools: analyze_sentiment(all_content)
    Tools->>External APIs: Claude API
    External APIs-->>Tools: Dynamic sentiments
    Tools-->>Agent: Sentiment results
    
    Agent->>Tools: synthesize_results(all_data)
    Tools-->>Agent: Comparative insights
    
    Agent->>Agent: Generate reasoning log
    Agent-->>API Gateway: Complete results + reasoning
    API Gateway-->>Frontend: Agent analysis response
    Frontend-->>User: Display results + agent reasoning
```

---

## 4. Frontend Component Hierarchy Diagram

```mermaid
graph TD
    A[App Root] --> B[DashboardComponent]
    
    B --> C[TopicInputComponent]
    B --> D[AgentReasoningComponent]
    B --> E[Results Section]
    B --> F[ErrorHandlingComponent]
    
    E --> G[TwitterSentimentComponent]
    E --> H[NewsSentimentComponent]
    E --> I[ComparativeInsightsComponent]
    
    D --> J[ReasoningSteps]
    D --> K[ToolsUsedPanel]
    D --> L[ConfidenceIndicator]
    
    G --> M[SentimentChart]
    G --> N[AgentInsights]
    G --> O[RepresentativeTweets]
    
    H --> P[CountryBreakdown]
    H --> Q[SentimentChart]
    H --> R[AgentInsights]
    
    I --> S[CrossSourcePatterns]
    I --> T[BiasDetection]
    I --> U[Recommendations]

    %% Styling
    classDef main fill:#e3f2fd
    classDef input fill:#e8f5e8
    classDef reasoning fill:#fff3e0
    classDef results fill:#f3e5f5
    classDef charts fill:#fce4ec
    classDef insights fill:#f1f8e9

    class A,B main
    class C input
    class D,J,K,L reasoning
    class E,G,H,I results
    class M,P,Q charts
    class N,O,R,S,T,U insights
```

---

## 5. Agent Tool Interaction Diagram

```mermaid
graph LR
    subgraph "SentimentAnalysisAgent"
        A[Agent Core<br/>LangChain Executor]
        B[Agent Memory]
        C[Decision Engine]
    end

    subgraph "Agent Tools"
        D[TwitterSearchTool]
        E[NewsSearchTool]
        F[CountryIdentificationTool]
        G[SentimentAnalysisTool]
        H[ResultSynthesisTool]
    end

    subgraph "External Services"
        I[Twitter API<br/>50K/month limit]
        J[Anthropic Claude<br/>3.5 Sonnet]
        K[News Websites<br/>Multiple sources]
    end

    A --> C
    C --> D
    C --> E
    C --> F
    C --> G
    C --> H

    D --> I
    E --> K
    F --> J
    G --> J
    H --> J

    D --> B
    E --> B
    F --> B
    G --> B
    H --> B

    B --> A

    %% Tool selection logic
    C -.->|"Topic: Global event"| F
    C -.->|"Need public opinion"| D
    C -.->|"Need media perspective"| E
    C -.->|"Analyze all content"| G
    C -.->|"Generate insights"| H

    %% Styling
    classDef agent fill:#e8f5e8
    classDef tools fill:#fff3e0
    classDef external fill:#f1f8e9

    class A,B,C agent
    class D,E,F,G,H tools
    class I,J,K external
```

---

## 6. Data Flow Diagram

```mermaid
flowchart TD
    A[User Input: Topic] --> B[Agent Analysis Request]
    B --> C{Agent Decision Engine}
    
    C -->|Global Topic| D[Country Identification]
    C -->|Public Interest| E[Twitter Analysis]
    C -->|Media Coverage| F[News Analysis]
    
    D --> G[Geographic Context]
    E --> H[Tweet Data]
    F --> I[News Articles]
    
    G --> J[Sentiment Analysis Tool]
    H --> J
    I --> J
    
    J --> K[Dynamic Sentiment Categories]
    K --> L[Result Synthesis Tool]
    
    L --> M[Comparative Insights]
    L --> N[Cross-Source Patterns]
    L --> O[Agent Recommendations]
    
    M --> P[Final Results]
    N --> P
    O --> P
    
    P --> Q[Agent Reasoning Log]
    Q --> R[Complete Response]
    R --> S[Frontend Display]

    %% Decision points
    C -.->|Rate Limited| T[Skip Twitter]
    C -.->|No News Sources| U[Focus on Available Data]
    T --> L
    U --> L

    %% Styling
    classDef input fill:#e3f2fd
    classDef decision fill:#fff3e0
    classDef processing fill:#e8f5e8
    classDef output fill:#f3e5f5

    class A,B input
    class C decision
    class D,E,F,G,H,I,J,K,L processing
    class M,N,O,P,Q,R,S output
```

---

## 7. Agent State Machine Diagram

```mermaid
stateDiagram-v2
    [*] --> Initializing
    
    Initializing --> AnalyzingTopic : Agent starts
    AnalyzingTopic --> PlanningStrategy : Topic understood
    
    PlanningStrategy --> ExecutingTools : Strategy decided
    ExecutingTools --> ProcessingResults : Tools completed
    
    state ExecutingTools {
        [*] --> IdentifyingCountries
        IdentifyingCountries --> CollectingTwitter
        IdentifyingCountries --> CollectingNews
        CollectingTwitter --> AnalyzingSentiment
        CollectingNews --> AnalyzingSentiment
        AnalyzingSentiment --> [*]
    }
    
    ProcessingResults --> SynthesizingInsights : Analysis complete
    SynthesizingInsights --> GeneratingReasoning : Insights ready
    GeneratingReasoning --> Completed : Reasoning logged
    
    ExecutingTools --> AdaptingStrategy : Tool failure
    AdaptingStrategy --> ExecutingTools : Strategy adapted
    AdaptingStrategy --> ProcessingResults : Continue with available data
    
    AnalyzingTopic --> Failed : Invalid input
    ExecutingTools --> Failed : Critical failure
    ProcessingResults --> Failed : Analysis failure
    
    Completed --> [*]
    Failed --> [*]
    
    note right of AdaptingStrategy
        Agent autonomously adapts
        when tools fail or data
        is limited
    end note
```

---

## 8. Frontend State Management Diagram

```mermaid
stateDiagram-v2
    [*] --> Idle
    
    Idle --> ValidatingInput : User enters topic
    ValidatingInput --> Idle : Invalid input
    ValidatingInput --> ExecutingAgent : Valid input
    
    ExecutingAgent --> DisplayingResults : Agent completes (30-90s)
    ExecutingAgent --> DisplayingError : Agent fails
    
    DisplayingResults --> ShowingReasoning : User clicks reasoning
    DisplayingResults --> ShowingInsights : User explores insights
    DisplayingResults --> Idle : New analysis
    
    ShowingReasoning --> DisplayingResults : Back to results
    ShowingInsights --> DisplayingResults : Back to results
    
    DisplayingError --> Idle : Retry
    DisplayingError --> ExecutingAgent : Retry same topic
    
    note right of ExecutingAgent
        Single loading state
        No polling required
        Agent executes autonomously
    end note
    
    note right of DisplayingResults
        Complete results available
        Agent reasoning included
        Interactive exploration
    end note
```

---

**Diagram Status**: Complete visual representation of agentic architecture  
**Usage**: Copy Mermaid code blocks into any Mermaid-compatible viewer or documentation system
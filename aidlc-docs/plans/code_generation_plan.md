# News Sentiment App - Code Generation Plan

## Document Information
- **Version**: 1.0
- **Created**: [Current Date]
- **Architecture**: AI Agent with Tool-based Architecture (LangChain + Claude 3.5 Sonnet)
- **Approach**: Phased development with testing after each phase

---

## Overview

This plan implements an **AI Agent-powered News Sentiment Analysis App** that autonomously analyzes public sentiment across Twitter and news sources. The agent makes intelligent decisions about data collection, adapts to failures, and provides explainable reasoning.

**Key Innovation**: Single autonomous AI agent replaces fixed workflow with intelligent, adaptive, transparent analysis.

---

## Phase 1: Core Agent Infrastructure 🤖

### 1.1 Project Setup and Dependencies
- [x] Create project structure with proper folder organization
- [x] Set up Python virtual environment with required dependencies
- [x] Configure environment variables and secrets management
- [x] Set up basic logging and configuration management
- [x] Create requirements.txt with all necessary packages

**Dependencies to Install**:
```
langchain>=0.1.0
langchain-anthropic>=0.1.0
langchain-community>=0.0.20
tweepy>=4.14.0
beautifulsoup4>=4.12.0
requests>=2.31.0
boto3>=1.34.0
python-dotenv>=1.0.0
```

**Deliverables**: 
- Project structure
- Environment setup
- Basic configuration

### 1.2 Agent Tools Development
- [x] Create base tool interface following LangChain BaseTool pattern
- [x] Implement RedditSearchTool with rate limiting and error handling (replaces Twitter)
- [x] Implement NewsSearchTool with multi-source content extraction
- [x] Implement CountryIdentificationTool using Claude API
- [x] Implement SentimentAnalysisTool with dynamic category discovery
- [x] Implement ResultSynthesisTool for insight generation
- [x] Add comprehensive error handling and recovery for all tools

**Deliverables**:
- 6 functional LangChain tools (Reddit, News, Country ID, Sentiment, Synthesis, + 1 backup)
- Tool testing suite
- Error handling framework

### 1.3 Core Agent Implementation
- [x] Create SentimentAnalysisAgent class using LangChain framework
- [x] Implement agent initialization with tool registration
- [x] Add agent memory and context management
- [x] Implement decision-making logic and reasoning capture
- [x] Add tool selection and execution orchestration
- [x] Implement adaptive strategy and error recovery
- [x] Add comprehensive logging and tracing

**Deliverables**:
- Functional AI agent
- Agent reasoning system
- Tool orchestration logic

**Questions for Clarification**:
1. Do you have API keys for Twitter and Anthropic Claude ready?
2. What's your preferred approach for handling API rate limits (wait vs skip)?
3. Should the agent cache results for repeated queries?

---

## Phase 2: Backend API and Lambda Function 🚀

### 2.1 Lambda Function Implementation
- [x] Create main Lambda handler for agent execution
- [x] Implement request validation and sanitization
- [x] Add agent initialization and execution logic
- [x] Implement response formatting and error handling
- [x] Add timeout management (15-minute Lambda limit)
- [x] Create agent health check functionality
- [x] Add comprehensive error logging and monitoring

**Deliverables**:
- Deployable Lambda function
- API request/response handling
- Error management system

### 2.2 DynamoDB Integration (Optional Caching)
- [x] Skipped - Stateless architecture confirmed ✅
- [x] No caching required per user preference
- [x] No user preferences storage needed
- [x] No data cleanup needed (stateless)
- [x] Simplified architecture without database

**Deliverables**:
- DynamoDB table definitions
- Data access layer
- Caching mechanism

### 2.3 API Gateway Configuration
- [x] Create API Gateway REST API configuration
- [x] Set up single agent endpoint with proper routing
- [x] Configure CORS for frontend integration
- [x] Add request/response validation
- [x] Set up extended timeout for agent execution (29 seconds API Gateway limit)
- [x] Configure error handling and status codes

**Deliverables**:
- Configured API Gateway
- Single agent endpoint
- CORS and security setup

**Confirmed Decisions**:
1. Stateless (no caching) ✅
2. AWS ap-south-1 region ✅
3. No authentication ✅

---

## Phase 3: Frontend React Application 🎨

### 3.1 Core React Components
- [ ] Set up React project with TypeScript
- [ ] Create TopicInputComponent with validation
- [ ] Implement AgentReasoningComponent for decision transparency
- [ ] Create RedditSentimentComponent with chart visualization
- [ ] Implement NewsSentimentComponent with country breakdown
- [ ] Create ComparativeInsightsComponent for agent insights
- [ ] Implement ErrorHandlingComponent with retry functionality

**Deliverables**:
- React application structure
- Core UI components
- Component interaction logic

### 3.2 Agent Integration and State Management
- [ ] Create AgentApiClient for backend communication
- [ ] Implement single API call pattern (no polling)
- [ ] Add loading states for agent execution (30-90 seconds)
- [ ] Create agent reasoning display logic
- [ ] Implement tool usage transparency features
- [ ] Add error handling and recovery UI

**Deliverables**:
- API integration layer
- State management
- Agent reasoning UI

### 3.3 Data Visualization and Charts
- [ ] Integrate chart library (Chart.js or similar)
- [ ] Create dynamic sentiment visualization components
- [ ] Implement responsive chart design
- [ ] Add interactive features for exploring results
- [ ] Create comparative analysis visualizations
- [ ] Add mobile-responsive design

**Deliverables**:
- Chart components
- Responsive design
- Interactive visualizations

**Confirmed Decisions**:
1. Chart.js for visualizations ✅
2. Tailwind CSS for styling ✅
3. Anonymous access (no authentication) ✅

---

## Phase 4: Integration and Testing 🧪

### 4.1 End-to-End Integration
- [ ] Connect frontend to backend API
- [ ] Test complete user flow from input to results
- [ ] Verify agent reasoning display functionality
- [ ] Test error handling and recovery scenarios
- [ ] Validate responsive design across devices
- [ ] Test concurrent user scenarios

**Deliverables**:
- Integrated application
- End-to-end testing
- Performance validation

### 4.2 Agent Quality Assurance
- [ ] Test agent decision-making with various topics
- [ ] Validate tool selection logic
- [ ] Test error recovery and adaptation scenarios
- [ ] Verify sentiment analysis quality and confidence
- [ ] Test cross-source comparative insights
- [ ] Validate agent reasoning clarity and accuracy

**Deliverables**:
- Agent testing suite
- Quality metrics
- Performance benchmarks

### 4.3 Deployment and Monitoring
- [ ] Deploy Lambda function to AWS
- [ ] Deploy React frontend to S3/CloudFront
- [ ] Set up monitoring and logging
- [ ] Configure alerts for agent failures
- [ ] Test production deployment
- [ ] Create deployment documentation

**Deliverables**:
- Production deployment
- Monitoring setup
- Deployment documentation

---

## Phase 5: Optimization and Enhancement 🚀

### 5.1 Performance Optimization
- [ ] Optimize agent execution time
- [ ] Implement tool result caching
- [ ] Add parallel tool execution where possible
- [ ] Optimize Lambda cold start times
- [ ] Improve frontend loading performance

**Deliverables**:
- Performance improvements
- Caching mechanisms
- Optimization metrics

### 5.2 Advanced Agent Features
- [ ] Enhance agent reasoning and decision quality
- [ ] Add more sophisticated error recovery strategies
- [ ] Implement agent learning from user feedback
- [ ] Add advanced sentiment category discovery
- [ ] Enhance cross-source comparative analysis

**Deliverables**:
- Enhanced agent capabilities
- Advanced features
- User feedback integration

---

## Technical Decisions Requiring Clarification

### Technical Decisions - CONFIRMED ✅

### 1. API Keys and External Services
- **Social Media**: Reddit API (free tier) instead of Twitter - provides rich discussion data
- **Anthropic Claude**: Confirmed access ✅
- **News Sources**: Balanced coverage (left/center/right wing sources) selected by LLM ✅

### 2. AWS Configuration  
- **Region**: ap-south-1 ✅
- **Budget**: $200 USD monthly ✅
- **Monitoring**: CloudWatch with 1-day log retention ✅

### 3. Frontend Preferences
- **Styling**: Tailwind CSS ✅
- **Charts**: Chart.js (lightweight, good documentation) ✅
- **Authentication**: Anonymous (Phase 1) ✅

### 4. Data and Privacy
- **Data Storage**: Stateless ✅
- **User Tracking**: None ✅
- **Privacy**: No special requirements ✅

### 5. Deployment Strategy
- **Environment**: Single production environment ✅
- **CI/CD**: CDK deployment scripts ✅
- **Domain**: CloudFront domain ✅

---

## Success Criteria

### Phase 1 Success Metrics
- [ ] All 6 agent tools functional and tested
- [ ] Agent can execute basic sentiment analysis
- [ ] Agent reasoning is captured and logged
- [ ] Error handling works for tool failures

### Phase 2 Success Metrics
- [ ] Lambda function deploys and executes successfully
- [ ] API Gateway responds within 90 seconds
- [ ] Agent handles concurrent requests (target: 10 concurrent)
- [ ] Error responses are properly formatted

### Phase 3 Success Metrics
- [ ] React app displays agent results correctly
- [ ] Agent reasoning is clearly presented to users
- [ ] Charts render sentiment data accurately
- [ ] Mobile responsive design works

### Phase 4 Success Metrics
- [ ] End-to-end user flow works smoothly
- [ ] Agent provides meaningful insights beyond basic sentiment
- [ ] Error recovery scenarios work as expected
- [ ] Performance meets targets (30-90 second response time)

### Phase 5 Success Metrics
- [ ] Agent decision quality is high (>90% relevant tool selection)
- [ ] User satisfaction with agent reasoning clarity
- [ ] Performance optimizations show measurable improvement

---

## Risk Mitigation

### Technical Risks
- **API Rate Limits**: Implement graceful degradation and user communication
- **Lambda Timeouts**: Optimize agent execution and add timeout handling
- **External API Failures**: Agent adaptation strategies for service outages
- **Cost Overruns**: Monitor API usage and implement cost controls

### Development Risks
- **Complexity**: Start with minimal viable agent and iterate
- **Integration Issues**: Test components independently before integration
- **Performance**: Regular performance testing throughout development

---

## Next Steps

1. **Review and Approve Plan**: Please review this plan and provide feedback
2. **Clarify Technical Decisions**: Answer the clarification questions above
3. **Set Up Development Environment**: Provide API keys and AWS access
4. **Begin Phase 1**: Start with agent infrastructure development

**Estimated Timeline**: 
- Phase 1: 1-2 weeks
- Phase 2: 1 week  
- Phase 3: 1-2 weeks
- Phase 4: 1 week
- Phase 5: 1 week

**Total Estimated Time**: 5-7 weeks for complete implementation

---

**Plan Status**: APPROVED - All Technical Decisions Confirmed ✅  
**Next Action**: Begin Phase 1 Implementation

## Reddit API Alternative
**Answer to your question**: Yes! Reddit is an excellent Twitter alternative:
- **Free API Access**: No cost for basic usage
- **Rich Discussion Data**: Longer-form discussions vs Twitter's character limit
- **Subreddit Targeting**: Can focus on news/politics subreddits for relevant content
- **Better Sentiment Context**: More detailed opinions and reasoning
- **No Rate Limit Issues**: More generous API limits than Twitter

**Implementation**: RedditSearchTool will search relevant subreddits (r/news, r/politics, r/worldnews) for discussions about the topic.
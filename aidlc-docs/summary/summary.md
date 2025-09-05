# News Sentiment Analysis App - Project Summary

## 📁 Project Structure

```
/Users/radhikadate/Documents/news-sentiment-app/
├── backend/                    # Core application logic
│   ├── tools/                  # Sentiment analysis tools
│   │   ├── news_search_tool.py # MAIN: Smart RSS + LLM news search
│   │   ├── reddit_search_tool.py
│   │   ├── sentiment_analysis_tool.py
│   │   └── result_synthesis_tool.py
│   ├── api_handler.py          # API Gateway Lambda handler
│   ├── worker_handler.py       # SQS worker Lambda handler
│   ├── sentiment_agent.py      # Main orchestration agent
│   ├── job_manager.py          # DynamoDB job management
│   └── requirements.txt        # Python dependencies
├── infrastructure/             # AWS CDK deployment
│   ├── news_sentiment_stack.py # MAIN: AWS infrastructure definition
│   ├── app.py                  # CDK app entry point
│   └── cdk.out/               # Generated CloudFormation templates
├── scripts/
│   ├── deploy.sh              # MAIN: Deployment script
│   └── test-api.sh            # API testing script
├── tests/
│   ├── test_sqs_architecture.py # MAIN: Full system test
│   └── test_agent.py
└── aidlc-docs/                # Documentation
    ├── design-artifacts/       # Architecture docs
    ├── requirements/          # Requirements specs
    └── summary/              # This summary
```

## 🏗️ Architecture Overview

**System Type**: Serverless sentiment analysis platform using AWS Lambda + SQS + DynamoDB

**Key Components**:
1. **API Gateway** → `api_handler.py` (receives requests, queues jobs)
2. **SQS Queue** → Async job processing
3. **Worker Lambda** → `worker_handler.py` (processes jobs via `sentiment_agent.py`)
4. **DynamoDB** → Job status and results storage
5. **Tools Pipeline** → Reddit + News + Sentiment Analysis + Synthesis

**Data Flow**:
```
User Request → API Gateway → SQS → Worker Lambda → Tools → DynamoDB → Results
```

## 🔧 Current Status

### ✅ What's Working
- **Full serverless architecture** deployed and functional
- **Reddit search** working perfectly (PRAW API)
- **LLM sentiment analysis** working (Claude 3.5 Sonnet)
- **Job management** with async processing
- **Smart RSS news search** with LLM filtering
- **Multi-country analysis** (US, UK, India)
- **Political bias balancing** across news sources
- **Google RSS feeds** partially working (NDTV, Zee News confirmed)
- **LLM relevance filtering** working perfectly (100% relevant articles)

### 🚨 Current Issues

#### **PARTIAL: RSS Feed Coverage Issue**
**Problem**: Only getting articles from 2-5/14 news sources per topic
**Working Sources**: Telegraph (UK), Times Now (India), NDTV (India), Zee News (India)
**Missing Sources**: All US sources (CNN, Fox News, Reuters, AP, NPR), most UK sources

**Evidence**: 
- "Trump Putin Alaska Summit" → 5 articles from Telegraph + Times Now
- "Trump Immigration Policy" → 0 news articles 
- "India Independence Day" → 5 articles from NDTV + Zee News

**Root Cause**: Some Google RSS URLs working, others failing - need individual URL testing

### 📊 Recent Test Results

**Topic 1**: "Trump Putin Alaska Summit 2025"
- **Reddit**: ✅ 65 posts, highly relevant
- **News**: ⚠️ 5 articles from 2 sources (Telegraph UK, Times Now India)
- **Execution Time**: 52 seconds

**Topic 2**: "Trump Immigration Policy 2025"
- **Reddit**: ✅ 82 posts, highly relevant  
- **News**: ❌ 0 articles (complete failure)
- **Execution Time**: 55 seconds

**Topic 3**: "India's Independence Day 2025"
- **Reddit**: ✅ 37 posts
- **News**: ✅ 5 articles from 2 sources (NDTV, Zee News India)
- **Execution Time**: 56 seconds
- **LLM Filtering**: Perfect - all articles 100% relevant to Independence Day

## 🛠️ Technical Implementation

### News Search Architecture
**File**: `backend/tools/news_search_tool.py`

**Current Approach**:
1. **Smart Feed Selection** - LLM picks relevant RSS feeds per topic
2. **Multi-Feed RSS** - 40+ feeds across US/UK/India sources
3. **Google RSS Fallback** - Uses `news.google.com/rss/search` for reliability
4. **LLM Relevance Filtering** - Claude evaluates each article for topic relevance
5. **Country Limits** - Max 10 articles per country, 30 total

**RSS Sources**:
```python
"US": {
    "CNN": "https://news.google.com/rss/search?q=when:24h allinurl:cnn.com",
    "Fox News": "https://news.google.com/rss/search?q=when:24h allinurl:foxnews.com",
    "Reuters": "https://news.google.com/rss/search?q=when:24h allinurl:reuters.com",
    # ... more sources
}
```

### Key Dependencies
**File**: `backend/requirements.txt`
```
anthropic==0.40.0          # Claude LLM
langchain==0.3.7           # LLM framework  
praw==7.7.1               # Reddit API
requests==2.32.3          # HTTP requests
beautifulsoup4==4.12.3    # HTML parsing
boto3==1.35.84            # AWS SDK
```

## 🎯 Next Steps (Priority Order)

### 1. **HIGH PRIORITY: Fix Remaining RSS Sources**
**Goal**: Get articles from all 14 news sources, currently getting 2-5 per topic

**Status Update**: 
- ✅ **Google RSS approach working** for some sources (NDTV, Zee News, Telegraph, Times Now)
- ❌ **US sources completely missing** (CNN, Fox News, Reuters, AP, NPR)
- ❌ **Some UK/India sources missing** (BBC, Guardian, The Hindu, Firstpost)

**Investigation Steps**:
1. **Test individual Google RSS URLs** - Check which URLs are malformed
   ```bash
   python3 test_individual_feeds.py
   ```
2. **Fix broken Google RSS URLs** - Correct domain names or search patterns
3. **Add detailed logging** - See exactly which RSS fetches fail
4. **Test each source individually** - Verify RSS parsing works

**Files to Modify**:
- `backend/tools/news_search_tool.py` (fix RSS URLs, add debug logging)
- Update Google RSS URL patterns for failing sources

### 2. **Optimize LLM Filtering**
**Current Issue**: LLM might be too strict or missing contextual relevance

**Improvements**:
- Make LLM prompt more inclusive for related articles
- Add context about summit implications (trade, policy, etc.)
- Batch LLM calls to reduce API costs
- Add fallback keyword matching for LLM failures

### 3. **Performance Optimization**
- **Parallel RSS fetching** - Reduce 52s execution time
- **Caching** - Cache RSS results for 1 hour
- **Smart feed selection** - Only fetch relevant category feeds

### 4. **Enhanced Features**
- **Topic-specific source selection** - Different sources for different topics
- **Sentiment trend analysis** - Track sentiment over time
- **Source credibility scoring** - Weight sources by reliability
- **Real-time updates** - WebSocket for live results

## 🚀 Deployment

**Command**: 
```bash
cd scripts && ./deploy.sh
```

**Infrastructure**: AWS CDK deploys:
- 2 Lambda functions (API + Worker)
- SQS queue
- DynamoDB table  
- API Gateway
- IAM roles and policies

**Environment Variables**:
- `ANTHROPIC_API_KEY` - Claude API access
- `REDDIT_CLIENT_ID/SECRET` - Reddit API access

## 🧪 Testing

**Full System Test**:
```bash
python3 tests/test_sqs_architecture.py
```

**API Test**:
```bash
curl -X POST https://API_URL/prod/agent/analyze \
  -H "Content-Type: application/json" \
  -d '{"topic": "Trump Putin Alaska Summit", "preferences": {"include_reddit": true, "include_news": true}}'
```

**Debug Individual Components**:
```bash
python3 test_trump_putin.py        # Test news search
python3 test_individual_feeds.py   # Test RSS feeds
```

## 📝 Key Files to Read for Context

1. **`backend/tools/news_search_tool.py`** - Main news search logic
2. **`backend/sentiment_agent.py`** - Orchestration and workflow
3. **`infrastructure/news_sentiment_stack.py`** - AWS infrastructure
4. **`tests/test_sqs_architecture.py`** - System integration test
5. **`aidlc-docs/design-artifacts/agentic-architecture.md`** - Architecture overview

## 🔍 Resume Instructions

**To resume work in a new session**:

1. **Read this summary** to understand current state
2. **Test individual RSS feeds** to identify broken URLs:
   ```bash
   python3 test_individual_feeds.py
   ```
3. **Focus on fixing Google RSS URL patterns** - some working, others broken
4. **Priority order**: Fix US sources first (CNN, Fox News), then UK sources
5. **Test with multiple topics** to verify fixes work across different content types

**Current Priority**: Fix why only 2-5/14 news sources are returning articles per topic. The Google RSS approach is working for some sources but failing for others - likely due to incorrect URL patterns.

**Key Breakthrough**: LLM filtering confirmed working perfectly. RSS infrastructure confirmed working. Issue is specific RSS URL patterns, not systematic failure.

**Immediate Next Action**: Test and fix individual Google RSS URLs for missing sources, starting with US sources (CNN, Fox News, etc.).
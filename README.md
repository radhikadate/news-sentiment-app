# News Sentiment Analysis App

*An AIDLC (AI-Driven Development Lifecycle) Project*

A serverless sentiment analysis platform that analyzes news topics across multiple countries and sources, providing comprehensive sentiment insights from both news media and Reddit discussions.

## 🏗️ Architecture

**Serverless AWS Architecture:**
- **API Gateway** → Receives analysis requests
- **SQS Queue** → Async job processing
- **Lambda Workers** → Process sentiment analysis
- **DynamoDB** → Store job results
- **Multi-source Analysis** → Reddit + News from US, UK, India

## 🚀 Features

- **Multi-country Analysis** - US, UK, and India news sources
- **Dual Platform Coverage** - News media + Reddit discussions
- **Smart RSS Fetching** - Google News RSS with LLM filtering
- **Political Balance** - Left, center, and right-leaning sources
- **Async Processing** - Background job execution with status tracking
- **Sentiment Analysis** - Claude 3.5 Sonnet powered analysis

## 📋 Prerequisites

### Required API Keys
1. **Anthropic API Key** - For Claude LLM sentiment analysis
   - Sign up at [Anthropic Console](https://console.anthropic.com/)
   - Create API key with sufficient credits

2. **Reddit API Credentials** - For Reddit post analysis
   - Create app at [Reddit Apps](https://www.reddit.com/prefs/apps)
   - Get Client ID and Client Secret

### Required Software
- **Python 3.9+**
- **AWS CLI** configured with appropriate permissions
- **AWS CDK** for infrastructure deployment
- **Node.js** (for CDK)

## ⚙️ Setup

### 1. Clone Repository
```bash
git clone <repository-url>
cd news-sentiment-app
```

### 2. Create Environment File
```bash
# Copy the example file
cp backend/.env.example backend/.env

# Edit with your actual credentials
nano backend/.env
```

**Required environment variables:**
```bash
ANTHROPIC_API_KEY=sk-ant-api03-your_actual_anthropic_key_here
REDDIT_CLIENT_ID=your_actual_reddit_client_id
REDDIT_CLIENT_SECRET=your_actual_reddit_client_secret
REDDIT_USER_AGENT=news-sentiment-app/1.0
```

### 3. Install Dependencies
```bash
# Python dependencies
pip install -r backend/requirements.txt

# CDK dependencies (for deployment)
cd infrastructure
npm install
```

### 4. Set Environment Variables for Deployment
```bash
# Export your API credentials for CDK deployment
export ANTHROPIC_API_KEY="your_actual_anthropic_key_here"
export REDDIT_CLIENT_ID="your_actual_reddit_client_id"
export REDDIT_CLIENT_SECRET="your_actual_reddit_client_secret"
```

### 5. Deploy Infrastructure
```bash
# Deploy to AWS (requires environment variables set above)
cd scripts
./deploy.sh
```

## 🧪 Testing

### Local Testing
```bash
# Test full system locally
python3 tests/test_sqs_architecture.py

# Test RSS news fetching (debug mode)
python3 testscript_rss_urls.py
```

### API Testing
```bash
# Test deployed API
./scripts/test-api.sh
```

## 📊 Usage

### Submit Analysis Request
```bash
curl -X POST https://your-api-url/prod/agent/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Climate change summit 2024",
    "preferences": {
      "include_reddit": true,
      "include_news": true
    }
  }'
```

### Check Results
```bash
curl https://your-api-url/prod/agent/results/{job_id}
```

## 🗂️ Project Structure

```
├── backend/                 # Core application logic
│   ├── tools/              # Sentiment analysis tools
│   ├── api_handler.py      # API Gateway handler
│   ├── worker_handler.py   # SQS worker handler
│   ├── sentiment_agent.py  # Main orchestration
│   └── .env               # Your credentials (create this!)
├── infrastructure/         # AWS CDK deployment
├── scripts/               # Deployment and test scripts
├── tests/                 # Test suites
└── aidlc-docs/           # Documentation
```

## 🔧 Configuration

### News Sources
- **US**: CNN, Fox News, Reuters, AP News, NPR
- **UK**: BBC, Guardian, Telegraph, The Sun
- **India**: Times Now, The Hindu, NDTV, Firstpost, Zee News

### Analysis Parameters
- **Max execution time**: 15 minutes
- **Reddit posts limit**: 100 per topic
- **News articles limit**: 30 total (10 per country)
- **Countries analyzed**: US, UK, India

## 🚨 Important Security Notes

1. **Never commit `.env` files** - Contains sensitive API keys
2. **Set environment variables before deployment** - CDK requires API keys as env vars
3. **Rotate API keys** if accidentally exposed
4. **Use AWS Secrets Manager** for production deployments (automatically configured)
5. **Monitor API usage** to avoid unexpected charges
6. **No hardcoded credentials** - All secrets loaded from environment variables

## 📈 Monitoring

- **CloudWatch Logs** - Lambda execution logs
- **DynamoDB Console** - Job status and results
- **API Gateway Console** - Request metrics
- **SQS Console** - Queue depth and processing

## 🛠️ Development

### Adding New News Sources
1. Update `backend/tools/news_search_tool.py`
2. Add RSS URLs or Google News site filters
3. Test with `testscript_rss_urls.py`

### Modifying Sentiment Analysis
1. Edit `backend/tools/sentiment_analysis_tool.py`
2. Update prompts in `backend/sentiment_agent.py`
3. Test with sample topics

## 📚 Documentation

- **Architecture Details**: `aidlc-docs/design-artifacts/`
- **API Specification**: `aidlc-docs/design-artifacts/agentic-api-specification.md`
- **Project Summary**: `aidlc-docs/summary/summary.md`

## 🐛 Troubleshooting

### Common Issues
1. **"No module named 'anthropic'"** - Run `pip install -r backend/requirements.txt`
2. **"Invalid API key"** - Check your `.env` file credentials
3. **"No articles found"** - Check RSS feeds with debug script
4. **Lambda timeout** - Increase timeout in CDK stack

### Debug Mode
```bash
# Run with detailed logging
python3 testscript_rss_urls.py
```

## 📄 License

This project is for educational and research purposes. Please respect API rate limits and terms of service for all integrated platforms.

---

**⚠️ Remember to create your `.env` file with actual API credentials before running!**
#!/bin/bash

# Test script for the deployed API
set -e

if [ -z "$1" ]; then
    echo "Usage: $0 <API_ENDPOINT>"
    echo "Example: $0 https://abc123.execute-api.ap-south-1.amazonaws.com/prod"
    exit 1
fi

API_ENDPOINT=$1

echo "🧪 Testing News Sentiment Analysis API..."

# Test health check
echo "📋 Testing health check..."
curl -X GET "${API_ENDPOINT}/agent/health" \
  -H "Content-Type: application/json" \
  | jq '.'

echo -e "\n🔍 Testing sentiment analysis..."

# Test sentiment analysis
curl -X POST "${API_ENDPOINT}/agent/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Climate change summit 2024",
    "user_preferences": {
      "include_reddit": true,
      "include_news": true,
      "max_sources": 10
    }
  }' \
  | jq '.'

echo -e "\n✅ API testing complete!"
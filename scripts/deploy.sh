#!/bin/bash

# News Sentiment App Deployment Script
set -e

echo "🚀 Deploying News Sentiment Analysis App..."

# Check if AWS CLI is configured
if ! aws sts get-caller-identity > /dev/null 2>&1; then
    echo "❌ AWS CLI not configured. Please run 'aws configure' first."
    exit 1
fi

# Check if CDK is installed
if ! command -v cdk &> /dev/null; then
    echo "❌ AWS CDK not found. Installing..."
    npm install -g aws-cdk
fi

# Navigate to infrastructure directory
cd infrastructure

# Install CDK dependencies
echo "📦 Installing CDK dependencies..."
pip install -r requirements.txt

# Bootstrap CDK (only needed once per account/region)
echo "🔧 Bootstrapping CDK..."
cdk bootstrap aws://$(aws sts get-caller-identity --query Account --output text)/ap-south-1

# Deploy the stack
echo "🏗️ Deploying infrastructure..."
cdk deploy --require-approval never

echo "✅ Deployment complete!"
echo "📋 To get the API endpoint, run: aws apigateway get-rest-apis --region ap-south-1"
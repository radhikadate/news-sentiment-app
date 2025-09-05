#!/bin/bash

# Package Lambda function with dependencies
set -e

echo "📦 Packaging Lambda function with dependencies..."

# Create temporary directory
TEMP_DIR=$(mktemp -d)
echo "Using temp directory: $TEMP_DIR"

# Copy backend code
cp -r backend/* $TEMP_DIR/

# Install dependencies in temp directory
cd $TEMP_DIR
pip install -r requirements.txt -t .

# Remove unnecessary files to reduce size
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
find . -name "*.pyc" -delete 2>/dev/null || true
find . -name "*.pyo" -delete 2>/dev/null || true

# Create deployment package
cd ..
rm -rf backend-packaged 2>/dev/null || true
mv $TEMP_DIR backend-packaged

echo "✅ Lambda package created in backend-packaged/"
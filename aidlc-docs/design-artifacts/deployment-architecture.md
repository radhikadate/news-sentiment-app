# News Sentiment Analysis - Deployment Architecture

## System Overview
Asynchronous sentiment analysis system using AWS serverless architecture with React frontend.

## Architecture Diagram (AWS Style)

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'primaryColor': '#FF9900', 'primaryTextColor': '#232F3E', 'primaryBorderColor': '#FF9900', 'lineColor': '#FF9900'}}}%%
graph TB
    %% Frontend Layer
    User[👤 User] --> S3[🏗️ S3<br/>Static Website<br/>React Frontend]
    S3 --> CF[☁️ CloudFront<br/>CDN]
    
    %% API Layer
    CF --> APIGW[🚪 API Gateway<br/>REST API]
    APIGW --> APILambda[⚡ API Lambda<br/>api_handler.py<br/>512MB, 30s]
    
    %% Queue Layer
    APILambda --> SQS[📬 SQS Queue<br/>sentiment-analysis-jobs]
    SQS --> DLQ[💀 Dead Letter Queue<br/>Failed jobs]
    
    %% Processing Layer
    SQS --> WorkerLambda[⚡ Worker Lambda<br/>worker_handler.py<br/>2GB, 15min]
    
    %% Data Layer
    APILambda --> DDB[🗄️ DynamoDB<br/>Jobs Table<br/>24hr TTL]
    WorkerLambda --> DDB
    
    %% Secrets Layer
    WorkerLambda --> Secrets[🔐 Secrets Manager<br/>API Keys]
    
    %% External Services
    WorkerLambda --> Reddit[🔴 Reddit API]
    WorkerLambda --> News[📰 News Sources]
    WorkerLambda --> Claude[🤖 Anthropic Claude]
    
    %% AWS Orange Theme
    classDef aws fill:#FF9900,stroke:#232F3E,stroke-width:2px,color:#FFFFFF
    classDef external fill:#146EB4,stroke:#232F3E,stroke-width:2px,color:#FFFFFF
    classDef user fill:#232F3E,stroke:#FF9900,stroke-width:2px,color:#FFFFFF
    
    class S3,CF,APIGW,APILambda,SQS,DLQ,WorkerLambda,DDB,Secrets aws
    class Reddit,News,Claude external
    class User user
```

## AWS Service Icons Reference
- 🏗️ **S3**: Static website hosting
- ☁️ **CloudFront**: Content delivery network  
- 🚪 **API Gateway**: REST API management
- ⚡ **Lambda**: Serverless compute
- 📬 **SQS**: Message queuing service
- 🗄️ **DynamoDB**: NoSQL database
- 🔐 **Secrets Manager**: Secure credential storage

## Request Flow

### 1. Job Submission Flow
```mermaid
sequenceDiagram
    participant U as User
    participant S3 as React App
    participant API as API Gateway
    participant AL as API Lambda
    participant SQS as SQS Queue
    participant DDB as DynamoDB
    
    U->>S3: Submit analysis request
    S3->>API: POST /agent/analyze
    API->>AL: Invoke API Lambda
    AL->>DDB: Create job (PENDING)
    AL->>SQS: Queue job message
    AL->>API: Return job_id
    API->>S3: 200 OK {job_id}
    S3->>U: Show "Analysis started"
    
    Note over AL,SQS: Response sent immediately<br/>No waiting for processing
```

### 2. Job Processing Flow
```mermaid
sequenceDiagram
    participant SQS as SQS Queue
    participant WL as Worker Lambda
    participant DDB as DynamoDB
    participant Reddit as Reddit API
    participant News as News Sources
    participant Claude as Claude API
    
    SQS->>WL: Trigger with job message
    WL->>DDB: Update status (PROCESSING)
    WL->>Reddit: Fetch discussions
    WL->>News: Scrape articles
    WL->>Claude: Analyze sentiment
    WL->>Claude: Synthesize results
    WL->>DDB: Update status (COMPLETED)
    
    Note over WL: Takes 30-90 seconds<br/>Runs independently
```

### 3. Results Polling Flow
```mermaid
sequenceDiagram
    participant U as User
    participant S3 as React App
    participant API as API Gateway
    participant AL as API Lambda
    participant DDB as DynamoDB
    
    loop Every 5 seconds
        S3->>API: GET /agent/results/{job_id}
        API->>AL: Invoke API Lambda
        AL->>DDB: Query job status
        DDB->>AL: Return job data
        AL->>API: Job status/results
        API->>S3: Response
        
        alt Job COMPLETED
            S3->>U: Show analysis results
        else Job PENDING
            S3->>U: Show progress indicator
        else Job FAILED
            S3->>U: Show error message
        end
    end
```

## Component Details

### Frontend (React + S3)
- **Technology**: React.js SPA
- **Hosting**: S3 Static Website + CloudFront
- **Features**: Job submission, real-time polling, results visualization

### API Lambda (Fast)
- **Purpose**: Handle HTTP requests only
- **Timeout**: 30 seconds (API Gateway limit)
- **Memory**: 512MB (lightweight)
- **Operations**: Create jobs, queue messages, return status

### Worker Lambda (Heavy)
- **Purpose**: Process sentiment analysis jobs
- **Timeout**: 15 minutes (maximum)
- **Memory**: 2GB (for AI processing)
- **Operations**: Reddit scraping, news analysis, Claude API calls

### SQS Queue
- **Purpose**: Decouple API from processing
- **Visibility Timeout**: 15 minutes (matches Lambda)
- **Dead Letter Queue**: 3 retry attempts
- **Benefits**: Reliability, scalability, observability

### DynamoDB
- **Table**: sentiment-analysis-jobs
- **Key**: job_id (UUID)
- **TTL**: 24 hours (automatic cleanup)
- **Status**: PENDING → PROCESSING → COMPLETED/FAILED

## Scalability & Reliability

### Auto-Scaling
- **API Lambda**: Scales to 1000 concurrent requests
- **Worker Lambda**: Scales based on SQS queue depth
- **SQS**: Unlimited message capacity
- **DynamoDB**: On-demand billing, auto-scaling

### Error Handling
- **API Errors**: Immediate HTTP error response
- **Processing Errors**: Jobs marked as FAILED in DynamoDB
- **Retry Logic**: SQS retries failed messages 3 times
- **Dead Letter Queue**: Captures permanently failed jobs

### Monitoring
- **CloudWatch Logs**: All Lambda execution logs
- **CloudWatch Metrics**: Queue depth, Lambda duration, error rates
- **DynamoDB Metrics**: Read/write capacity, throttling
- **Cost Tracking**: Per-service billing visibility

## Security

### API Security
- **CORS**: Configured for frontend domain
- **Rate Limiting**: API Gateway throttling
- **Input Validation**: Request body validation

### Secrets Management
- **API Keys**: Stored in AWS Secrets Manager
- **Access Control**: Lambda execution roles only
- **Encryption**: At-rest and in-transit

### Network Security
- **VPC**: Not required (public APIs only)
- **HTTPS**: Enforced on all endpoints
- **IAM**: Least privilege access

## Cost Optimization

### Pay-per-Use
- **Lambda**: Charged per request + duration
- **SQS**: $0.40 per million requests
- **DynamoDB**: On-demand pricing
- **S3**: Static hosting costs minimal

### Resource Efficiency
- **API Lambda**: Small memory footprint
- **Worker Lambda**: Right-sized for AI workloads
- **TTL**: Automatic data cleanup
- **CloudFront**: CDN caching reduces origin requests

## Future Enhancements

### Performance
- **Lambda Provisioned Concurrency**: Reduce cold starts
- **ElastiCache**: Cache frequent analysis results
- **Step Functions**: Complex workflow orchestration

### Features
- **WebSocket API**: Real-time result streaming
- **Batch Processing**: Multiple topics at once
- **Historical Analytics**: Trend analysis over time
#!/usr/bin/env python3
import aws_cdk as cdk
from news_sentiment_stack import NewsSentimentStack

app = cdk.App()
NewsSentimentStack(app, "NewsSentimentStack",
    env=cdk.Environment(region="ap-south-1")
)

app.synth()
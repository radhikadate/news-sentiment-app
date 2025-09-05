import os
import json
import boto3
from dotenv import load_dotenv

load_dotenv()

class Config:
    _secrets = None
    
    @classmethod
    def _load_secrets(cls):
        if cls._secrets is None:
            secret_arn = os.getenv("SECRET_ARN")
            if secret_arn:
                # Running in Lambda - get from Secrets Manager
                client = boto3.client('secretsmanager')
                response = client.get_secret_value(SecretId=secret_arn)
                cls._secrets = json.loads(response['SecretString'])
            else:
                # Running locally - get from environment
                cls._secrets = {
                    "ANTHROPIC_API_KEY": os.getenv("ANTHROPIC_API_KEY"),
                    "REDDIT_CLIENT_ID": os.getenv("REDDIT_CLIENT_ID"),
                    "REDDIT_CLIENT_SECRET": os.getenv("REDDIT_CLIENT_SECRET")
                }
        return cls._secrets
    
    @property
    def ANTHROPIC_API_KEY(self):
        return self._load_secrets().get("ANTHROPIC_API_KEY")
    
    @property
    def REDDIT_CLIENT_ID(self):
        return self._load_secrets().get("REDDIT_CLIENT_ID")
    
    @property
    def REDDIT_CLIENT_SECRET(self):
        return self._load_secrets().get("REDDIT_CLIENT_SECRET")
    
    REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT", "news-sentiment-app/1.0")
    
    # Agent settings
    MAX_EXECUTION_TIME = 900  # 15 minutes
    CONFIDENCE_THRESHOLD = 0.85
    MAX_REDDIT_POSTS = 100
    MAX_NEWS_SOURCES = 20
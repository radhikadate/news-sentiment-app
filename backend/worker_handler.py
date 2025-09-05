import json
import logging
import os
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from job_manager import JobManager
from sentiment_agent import SentimentAnalysisAgent

def lambda_handler(event, context):
    """Worker Lambda handler - processes jobs from SQS queue"""
    
    logger.info("Worker Handler called")
    logger.info(f"Event: {json.dumps(event, default=str)}")
    
    # Initialize job manager
    table_name = os.environ.get('JOBS_TABLE_NAME')
    job_manager = JobManager(table_name)
    
    # Process each SQS message
    for record in event.get('Records', []):
        try:
            # Parse SQS message
            message_body = json.loads(record['body'])
            job_id = message_body['job_id']
            topic = message_body['topic']
            preferences = message_body['preferences']
            
            logger.info(f"Processing job {job_id} for topic: {topic}")
            
            # Update job status to processing
            job_manager.update_job_status(job_id, 'PROCESSING')
            
            # Run the sentiment analysis
            agent = SentimentAnalysisAgent()
            result = agent.analyze(topic, preferences)
            
            # Update job with results
            if result.get('success'):
                job_manager.update_job_status(job_id, 'COMPLETED', results=result)
                logger.info(f"Job {job_id} completed successfully")
            else:
                error_msg = result.get('error', {}).get('message', 'Unknown error')
                job_manager.update_job_status(job_id, 'FAILED', error=error_msg)
                logger.error(f"Job {job_id} failed: {error_msg}")
                
        except Exception as e:
            logger.error(f"Failed to process SQS record: {e}")
            # Try to update job status if we have job_id
            try:
                message_body = json.loads(record['body'])
                job_id = message_body.get('job_id')
                if job_id:
                    job_manager.update_job_status(job_id, 'FAILED', error=str(e))
            except:
                pass  # If we can't even parse the message, let SQS handle retry
            
            # Re-raise to trigger SQS retry/DLQ
            raise
    
    return {'statusCode': 200}
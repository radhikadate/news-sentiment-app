import json
import logging
import os
import boto3
from typing import Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from job_manager import JobManager

def lambda_handler(event, context):
    """API Lambda handler - handles HTTP requests, queues jobs"""
    
    logger.info("API Handler called")
    
    try:
        http_method = event.get('httpMethod')
        path = event.get('path', '')
        
        # Initialize job manager
        table_name = os.environ.get('JOBS_TABLE_NAME')
        job_manager = JobManager(table_name)
        
        # Health check
        if http_method == 'GET' and 'health' in path:
            return create_response(200, {
                'status': 'healthy',
                'service': 'sentiment-analysis-api',
                'timestamp': context.aws_request_id
            })
        
        # Get job results
        if http_method == 'GET' and 'results' in path:
            job_id = event.get('pathParameters', {}).get('job_id')
            if not job_id:
                return create_response(400, {'error': 'Job ID required'})
            
            job_data = job_manager.get_job(job_id)
            return create_response(200, job_data)
        
        # Submit new analysis job
        if http_method == 'POST' and 'analyze' in path:
            body = json.loads(event.get('body', '{}'))
            topic = body.get('topic')
            preferences = body.get('preferences', {})
            
            if not topic:
                return create_response(400, {
                    'error': 'Topic is required for analysis'
                })
            
            # Create job in database
            job_id = job_manager.create_job(topic, preferences)
            
            # Send job to SQS queue
            queue_url = os.environ.get('JOB_QUEUE_URL')
            sqs = boto3.client('sqs')
            
            message_body = {
                'job_id': job_id,
                'topic': topic,
                'preferences': preferences
            }
            
            try:
                sqs.send_message(
                    QueueUrl=queue_url,
                    MessageBody=json.dumps(message_body)
                )
                logger.info(f"Job {job_id} queued successfully")
            except Exception as e:
                logger.error(f"Failed to queue job {job_id}: {e}")
                job_manager.update_job_status(job_id, 'FAILED', error=f"Queue error: {str(e)}")
                return create_response(500, {'error': 'Failed to queue job'})
            
            return create_response(200, {
                'job_id': job_id,
                'status': 'PENDING',
                'message': 'Analysis queued. Use job_id to check results.'
            })
        
        return create_response(404, {'error': 'Endpoint not found'})
        
    except Exception as e:
        logger.error(f"API handler error: {str(e)}")
        return create_response(500, {'error': str(e)})

def create_response(status_code: int, body: Dict[str, Any]) -> Dict[str, Any]:
    """Create standardized API response"""
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(body)
    }
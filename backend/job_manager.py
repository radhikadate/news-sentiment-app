import boto3
import json
import time
import uuid
import logging
from typing import Dict, Any
from datetime import datetime, timedelta
from decimal import Decimal

logger = logging.getLogger(__name__)

class JobManager:
    def __init__(self, table_name: str):
        self.dynamodb = boto3.resource('dynamodb')
        self.table = self.dynamodb.Table(table_name)
    
    def create_job(self, topic: str, preferences: Dict = None) -> str:
        """Create a new analysis job and return job ID"""
        job_id = str(uuid.uuid4())
        current_time = int(time.time())
        ttl_time = current_time + 86400  # 24 hours from now
        
        job_item = {
            'job_id': job_id,
            'status': 'PENDING',
            'topic': topic,
            'preferences': preferences or {},
            'created_at': current_time,
            'updated_at': current_time,
            'ttl': ttl_time
        }
        
        try:
            self.table.put_item(Item=job_item)
            logger.info(f"Created job {job_id} for topic: {topic}")
            return job_id
        except Exception as e:
            logger.error(f"Failed to create job: {e}")
            raise
    
    def update_job_status(self, job_id: str, status: str, results: Dict = None, error: str = None):
        """Update job status and optionally store results"""
        update_expression = "SET #status = :status, updated_at = :updated_at"
        expression_values = {
            ':status': status,
            ':updated_at': int(time.time())
        }
        expression_names = {'#status': 'status'}
        
        if results:
            update_expression += ", results = :results"
            expression_values[':results'] = self._convert_floats_to_decimal(results)
        
        if error:
            update_expression += ", error_message = :error"
            expression_values[':error'] = error
        
        try:
            self.table.update_item(
                Key={'job_id': job_id},
                UpdateExpression=update_expression,
                ExpressionAttributeValues=expression_values,
                ExpressionAttributeNames=expression_names
            )
            logger.info(f"Updated job {job_id} status to {status}")
        except Exception as e:
            logger.error(f"Failed to update job {job_id}: {e}")
            raise
    
    def get_job(self, job_id: str) -> Dict[str, Any]:
        """Get job status and results"""
        try:
            response = self.table.get_item(Key={'job_id': job_id})
            if 'Item' not in response:
                return {'error': 'Job not found', 'status': 'NOT_FOUND'}
            
            job = response['Item']
            
            # Calculate estimated completion time for pending jobs
            if job['status'] == 'PENDING':
                created_at = job['created_at']
                elapsed = int(time.time()) - created_at
                estimated_completion = max(0, 90 - elapsed)  # Estimate 90 seconds total
                job['estimated_completion_seconds'] = estimated_completion
            
            # Convert Decimal back to float for JSON serialization
            return self._convert_decimal_to_float(job)
        except Exception as e:
            logger.error(f"Failed to get job {job_id}: {e}")
            return {'error': str(e), 'status': 'ERROR'}
    
    def _convert_floats_to_decimal(self, obj):
        """Recursively convert float values to Decimal for DynamoDB compatibility"""
        if isinstance(obj, float):
            return Decimal(str(obj))
        elif isinstance(obj, dict):
            return {k: self._convert_floats_to_decimal(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._convert_floats_to_decimal(item) for item in obj]
        else:
            return obj
    
    def _convert_decimal_to_float(self, obj):
        """Recursively convert Decimal values back to float for JSON serialization"""
        if isinstance(obj, Decimal):
            return float(obj)
        elif isinstance(obj, dict):
            return {k: self._convert_decimal_to_float(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._convert_decimal_to_float(item) for item in obj]
        else:
            return obj
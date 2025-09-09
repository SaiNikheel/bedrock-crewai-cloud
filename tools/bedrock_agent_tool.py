#!/usr/bin/env python3
"""
Bedrock Agent Tool for CrewAI Integration
This tool allows CrewAI agents to interact with AWS Bedrock agents
"""

import os
import json
import boto3
from boto3.session import Session
from typing import Optional


class BedrockAgentTool:
    """Simple tool class for Bedrock agent integration"""
    
    def __init__(self):
        self.name = "Bedrock Agent Tool"
        self.description = (
            "Tool to interact with AWS Bedrock agents. "
            "Use this when you need to execute code, perform calculations, "
            "or run complex operations that require Bedrock agent capabilities."
        )
        self._setup_aws_credentials()

    def _setup_aws_credentials(self):
        """Setup AWS credentials from environment variables"""
        # Get AWS credentials from environment variables
        aws_access_key_id = os.getenv('AWS_ACCESS_KEY_ID')
        aws_secret_access_key = os.getenv('AWS_SECRET_ACCESS_KEY')
        aws_session_token = os.getenv('AWS_SESSION_TOKEN')
        
        # Check if credentials are available
        if not all([aws_access_key_id, aws_secret_access_key, aws_session_token]):
            print("⚠️ AWS credentials not found in environment variables")
            print("Please set AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and AWS_SESSION_TOKEN")
            # For demo purposes, you can set them here temporarily
            # In production, these should be set via environment variables or AWS IAM roles
            return
        
        # Set environment variables
        os.environ['AWS_ACCESS_KEY_ID'] = aws_access_key_id
        os.environ['AWS_SECRET_ACCESS_KEY'] = aws_secret_access_key
        os.environ['AWS_SESSION_TOKEN'] = aws_session_token
        
        # Setup AWS session
        self.boto_session = Session(
            aws_access_key_id=aws_access_key_id,
            aws_secret_access_key=aws_secret_access_key,
            aws_session_token=aws_session_token,
            region_name='us-east-1'
        )
        
        # Create bedrock-agentcore client
        self.bedrock_agentcore = self.boto_session.client('bedrock-agentcore')
        
        # Default agent ARN from your agent.py file
        self.default_agent_arn = "arn:aws:bedrock-agentcore:us-east-1:928734899669:runtime/auto_permissions_agent-K292735whQ"

    def run(self, prompt: str, agent_arn: Optional[str] = None) -> str:
        """Execute the Bedrock agent with the given prompt"""
        try:
            # Use provided agent ARN or default
            target_agent_arn = agent_arn or self.default_agent_arn
            
            print(f"🤖 Invoking Bedrock Agent: {target_agent_arn}")
            print(f"📝 Prompt: {prompt[:100]}...")
            
            # Invoke the agent
            response = self.bedrock_agentcore.invoke_agent_runtime(
                agentRuntimeArn=target_agent_arn,
                payload=json.dumps({"prompt": prompt}).encode('utf-8')
            )
            
            # Process the response
            if 'response' in response:
                streaming_body = response['response']
                result = streaming_body.read().decode('utf-8')
                
                print("✅ Bedrock Agent Response received")
                return result
            else:
                return "❌ Unexpected response format from Bedrock agent"
                
        except Exception as e:
            error_msg = f"❌ Error invoking Bedrock agent: {str(e)}"
            print(error_msg)
            return error_msg

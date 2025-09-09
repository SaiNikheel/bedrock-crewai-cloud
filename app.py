#!/usr/bin/env python3
"""
Flask App for CrewAI Cloud Deployment
Provides HTTP endpoint for cloud platforms to invoke the Bedrock crew
"""

from flask import Flask, request, jsonify
import sys
import os

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from crew import create_bedrock_crew

app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run():
    """Main endpoint for cloud platforms to invoke the Bedrock crew"""
    try:
        # Get inputs from request (optional for this demo)
        inputs = request.json or {}
        
        print("🚀 Starting Bedrock CrewAI execution via cloud endpoint")
        print(f"📥 Received inputs: {inputs}")
        
        # Create and run the crew
        crew = create_bedrock_crew()
        result = crew.kickoff()
        
        print("✅ Crew execution completed successfully")
        
        # Return the result
        return jsonify({
            "status": "success",
            "output": str(result),
            "message": "Bedrock CrewAI execution completed successfully"
        })
        
    except Exception as e:
        error_msg = f"Error executing Bedrock crew: {str(e)}"
        print(f"❌ {error_msg}")
        
        return jsonify({
            "status": "error",
            "error": error_msg,
            "message": "Bedrock CrewAI execution failed"
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "message": "Bedrock CrewAI service is running",
        "version": "1.0.0"
    })

@app.route('/', methods=['GET'])
def home():
    """Home endpoint with project information"""
    return jsonify({
        "name": "Bedrock CrewAI Cloud Project",
        "description": "CrewAI agents integrated with AWS Bedrock",
        "endpoints": {
            "/run": "POST - Execute the Bedrock crew",
            "/health": "GET - Health check",
            "/": "GET - Project information"
        },
        "features": [
            "AWS Bedrock agent integration",
            "Data analysis capabilities",
            "Mathematical calculations",
            "Timestamp generation"
        ]
    })

if __name__ == "__main__":
    print("🌐 Starting Bedrock CrewAI Flask app")
    print("📡 Available endpoints:")
    print("   POST /run - Execute the Bedrock crew")
    print("   GET /health - Health check")
    print("   GET / - Project information")
    
    app.run(host='0.0.0.0', port=5000, debug=True)

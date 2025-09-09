#!/usr/bin/env python3
"""
Main execution script for Bedrock CrewAI Cloud Project
Simple demonstration of CrewAI agents working with AWS Bedrock
"""

import sys
import os

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from crew import run_simple_demo


def main():
    """Main function to run the Bedrock CrewAI demo"""
    
    print("🎯 Bedrock CrewAI Cloud Project")
    print("=" * 60)
    print("This project demonstrates CrewAI agents working with AWS Bedrock")
    print("Ready for cloud deployment to CrewAI Cloud dashboard")
    print("=" * 60)
    
    try:
        # Run the demo
        result = run_simple_demo()
        
        if result:
            print("\n🎉 Project completed successfully!")
            print("✅ CrewAI agents successfully integrated with Bedrock")
        else:
            print("\n⚠️ Project completed with some issues")
            
    except KeyboardInterrupt:
        print("\n\n⏹️ Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please check your AWS credentials and Bedrock agent configuration")


if __name__ == "__main__":
    main()

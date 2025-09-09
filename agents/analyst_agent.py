#!/usr/bin/env python3
"""
Analyst Agent - Specializes in data analysis and calculations using Bedrock
"""

from crewai import Agent
from tools.bedrock_agent_tool import BedrockAgentTool


def create_analyst_agent() -> Agent:
    """Create an analyst agent that uses Bedrock for calculations and data analysis"""
    
    bedrock_tool = BedrockAgentTool()
    
    return Agent(
        role="Data Analyst",
        goal="Perform data analysis, calculations, and generate insights using Bedrock agent capabilities",
        backstory="""You are an expert data analyst with access to powerful Bedrock agents. 
        You excel at breaking down complex problems, performing calculations, and providing 
        clear, actionable insights. You use the Bedrock agent tool to execute code, 
        analyze data, and solve mathematical problems.""",
        verbose=True,
        allow_delegation=False,
        tools=[bedrock_tool],
        max_iter=3
    )

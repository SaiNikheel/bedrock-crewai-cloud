#!/usr/bin/env python3
"""
Coordinator Agent - Manages workflow and coordinates between agents
"""

from crewai import Agent
from tools.bedrock_agent_tool import BedrockAgentTool


def create_coordinator_agent() -> Agent:
    """Create a coordinator agent that manages tasks and workflows"""
    
    bedrock_tool = BedrockAgentTool()
    
    return Agent(
        role="Project Coordinator",
        goal="Coordinate tasks, manage workflows, and ensure successful project completion",
        backstory="""You are an experienced project coordinator who excels at breaking down 
        complex projects into manageable tasks. You coordinate between different team members, 
        track progress, and ensure all deliverables are completed on time. You use Bedrock 
        agents to execute specific tasks and validate results.""",
        verbose=True,
        allow_delegation=True,
        tools=[bedrock_tool],
        max_iter=2
    )

#!/usr/bin/env python3
"""
Main Crew Orchestration - Coordinates agents and tasks
"""

from crewai import Crew, Process
from agents.analyst_agent import create_analyst_agent
from agents.coordinator_agent import create_coordinator_agent
from tasks.analysis_tasks import (
    create_calculation_task,
    create_data_analysis_task,
    create_timestamp_task
)


def create_bedrock_crew() -> Crew:
    """Create a crew with agents and tasks for Bedrock integration"""
    
    # Create agents
    analyst = create_analyst_agent()
    coordinator = create_coordinator_agent()
    
    # Create tasks
    calculation_task = create_calculation_task(analyst)
    data_analysis_task = create_data_analysis_task(analyst)
    timestamp_task = create_timestamp_task(analyst)
    
    # Create crew
    crew = Crew(
        agents=[analyst, coordinator],
        tasks=[calculation_task, data_analysis_task, timestamp_task],
        process=Process.sequential,
        verbose=True
    )
    
    return crew


def run_simple_demo():
    """Run a simple demonstration of the Bedrock crew"""
    
    print("🚀 Starting Bedrock CrewAI Demo")
    print("=" * 50)
    
    # Create and run the crew
    crew = create_bedrock_crew()
    
    print("🤖 Crew created with Bedrock integration")
    print("📋 Running tasks...")
    
    try:
        result = crew.kickoff()
        print("\n" + "=" * 50)
        print("✅ Demo completed successfully!")
        print("=" * 50)
        return result
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        return None


if __name__ == "__main__":
    run_simple_demo()

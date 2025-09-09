#!/usr/bin/env python3
"""
Analysis Tasks - Tasks for data analysis and calculations
"""

from crewai import Task


def create_calculation_task(analyst_agent) -> Task:
    """Create a task for performing calculations using Bedrock"""
    
    return Task(
        description="""Perform a mathematical calculation using the Bedrock agent. 
        Calculate the result of 25 * 4 and verify the answer is 100. 
        Use the Bedrock agent tool to execute this calculation and return the result.""",
        expected_output="A clear calculation result showing 25 * 4 = 100 with confirmation that the calculation was successful",
        agent=analyst_agent
    )


def create_data_analysis_task(analyst_agent) -> Task:
    """Create a task for data analysis using Bedrock"""
    
    return Task(
        description="""Perform data analysis using the Bedrock agent. 
        Create a simple dataset with items ['X', 'Y', 'Z'] and values [10, 20, 30]. 
        Calculate the total sum and provide a summary of the analysis.""",
        expected_output="A data analysis report showing the dataset, total sum (60), and summary of findings",
        agent=analyst_agent
    )


def create_timestamp_task(analyst_agent) -> Task:
    """Create a task for timestamp generation using Bedrock"""
    
    return Task(
        description="""Generate a current timestamp using the Bedrock agent. 
        Get the current date and time, format it properly, and confirm the operation was successful.""",
        expected_output="A formatted timestamp showing the current date and time with confirmation of successful execution",
        agent=analyst_agent
    )


from crewai import Task

# 1. Create tasks
task1 = Task(
    description="Research the future of AI in 2026",
    agent=planner,
    expected_output="3 key research points"
)

task2 = Task(
    description="Draft a blog post based on research",
    agent=executor,
    expected_output="Blog post draft"
)

task3 = Task(
    description="Review and improve the draft",
    agent=reviewer,
    expected_output="Final polished blog post"
)

from crewai import Crew

# 2. Create a crew
crew = Crew(
    agents=[planner, executor, reviewer],
    tasks=[task1, task2, task3],
    verbose=True
)

# 3. Run the crew
result = crew.kickoff(inputs={'topic': 'Future of AI in 2026'})
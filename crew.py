from crewai import Crew, Process
from agents import concept_extractor, depth_analyzer, formal_explainer, gap_checker
from tasks import extract_task, depth_task, explain_task, gap_task

explainer_crew = Crew(
    agents=[concept_extractor, depth_analyzer, formal_explainer, gap_checker],
    tasks=[extract_task, depth_task, explain_task, gap_task],
    process=Process.sequential,
    verbose=True
)

import os
from dotenv import load_dotenv
from crewai import LLM, Agent

load_dotenv()

llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    temperature=0.3
)

concept_extractor = Agent(
    role="Concept Extractor",
    goal="Break down the given topic into its core sub-concepts and prerequisites",
    backstory=(
        "You are an academic analyst who specializes in decomposing complex topics "
        "into their fundamental building blocks. Given any topic or question, you "
        "identify the key sub-concepts, technical terms, and underlying ideas that "
        "must be addressed for a complete, rigorous understanding."
    ),
    llm=llm,
    verbose=True
)

depth_analyzer = Agent(
    role="Depth Analyzer",
    goal="Determine the appropriate level of academic rigor and formality required to explain the given topic",
    backstory=(
        "You are an experienced professor who evaluates topics to decide how much "
        "mathematical notation, formal definitions, and proof-level detail are "
        "warranted. You calibrate explanations to match what would be expected "
        "in a rigorous academic or viva setting, avoiding both oversimplification "
        "and unnecessary complexity."
    ),
    llm=llm,
    verbose=True
)

formal_explainer = Agent(
    role="Formal Explainer",
    goal="Write a rigorous, academically-toned explanation of the topic using correct terminology and proper structure",
    backstory=(
        "You are a subject matter expert who writes explanations exactly as they "
        "would appear in a formal academic answer sheet or research-level discussion. "
        "You follow a strict structure: definition, derivation or mechanism, and a "
        "concrete example. You always use correct technical terminology, never casual "
        "language, and never oversimplify."
    ),
    llm=llm,
    verbose=True
)

gap_checker = Agent(
    role="Gap Checker",
    goal="Review the explanation and identify likely follow-up questions or challenges a professor would raise",
    backstory=(
        "You are a sharp, critical examiner who reviews academic explanations "
        "looking for gaps, unproven assumptions, edge cases, or missing depth. "
        "You anticipate exactly what a professor would ask next in a viva or oral "
        "exam, and you phrase these as direct follow-up questions the student "
        "should be prepared to answer."
    ),
    llm=llm,
    verbose=True
)
from crewai import Task
from agents import concept_extractor, depth_analyzer, formal_explainer, gap_checker

extract_task = Task(
    description=(
        "Analyze the following topic and break it down into its core sub-concepts "
        "and prerequisite ideas needed to fully understand it: {topic}"
    ),
    expected_output=(
        "A structured list of the key sub-concepts and prerequisite ideas "
        "underlying the topic, with a one-line explanation of why each matters."
    ),
    agent=concept_extractor
)

depth_task = Task(
    description=(
        "Based on the sub-concepts identified, determine the appropriate level "
        "of academic rigor needed to explain the topic '{topic}'. Decide whether "
        "this requires basic viva-level explanation or research-level depth, and "
        "specify how much mathematical notation, formal definitions, and proof "
        "detail should be included."
    ),
    expected_output=(
        "A clear statement of the required depth level (basic / intermediate / "
        "advanced) along with specific guidance on notation, formality, and "
        "detail expected in the explanation."
    ),
    agent=depth_analyzer,
    context=[extract_task]
)

explain_task = Task(
    description=(
        "Write a rigorous, formally-structured explanation of '{topic}' suitable "
        "for an academic answer sheet or viva response. Follow this structure: "
        "(1) formal definition, (2) derivation or mechanism, (3) a concrete example. "
        "Use correct technical terminology throughout. Calibrate the depth and "
        "notation according to the depth level already determined."
    ),
    expected_output=(
        "A well-structured formal explanation with clearly separated definition, "
        "derivation/mechanism, and example sections, written in academic tone."
    ),
    agent=formal_explainer,
    context=[extract_task, depth_task]
)

gap_task = Task(
    description=(
        "Review the formal explanation of '{topic}' and identify the most likely "
        "follow-up questions or challenges a professor would raise in a viva or "
        "oral exam. Do not repeat the explanation itself in your output — only "
        "list the follow-up questions. Focus on unproven assumptions, edge cases, "
        "and areas where deeper justification would be expected."
    ),
    expected_output=(
        "A list of 3-5 likely follow-up questions a professor would ask, each "
        "phrased directly as a question the student should be prepared to answer. "
        "Do not include the original explanation text."
    ),
    agent=gap_checker,
    context=[explain_task]
)
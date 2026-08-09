def normalize(text):
    return (
        text.lower()
        .replace("-", " ")
        .replace("/", " ")
        .replace("(", " ")
        .replace(")", " ")
        .replace(",", " ")
    )


def skills_match(student_skill, required_skill):

    student = normalize(student_skill)
    required = normalize(required_skill)

    # Exact match
    if student == required:
        return True

    # Student skill is part of required skill
    if student in required:
        return True

    # Required skill is part of student skill
    if required in student:
        return True

    # Important keyword matching
    keywords = {
        "python": ["python", "python scripting"],
        "bash": ["bash", "shell", "shell scripting"],
        "javascript": ["javascript", "js"],
        "html": ["html"],
        "css": ["css"],
        "sql": ["sql", "mysql", "postgresql"],
        "git": ["git", "github"],
        "linux": ["linux", "linux administration", "linux system administration"],
        "networking": ["networking", "network security"],
        "rest api": ["rest", "rest api", "api"],
        "docker": ["docker", "container", "containers"],
        "react": ["react", "reactjs"]
    }

    for values in keywords.values():

        student_has = any(
            value in student
            for value in values
        )

        required_has = any(
            value in required
            for value in values
        )

        if student_has and required_has:
            return True

    return False


def analyze_skills(student_skills, career_goal, required_skills=None):

    career_goal = career_goal.strip()

    if required_skills is None:
        required_skills = []

    matched = []
    missing = []

    for required_skill in required_skills:

        found = False

        for student_skill in student_skills:

            if skills_match(
                student_skill,
                required_skill
            ):
                found = True
                break

        if found:
            matched.append(required_skill)
        else:
            missing.append(required_skill)

    return {
        "career": career_goal,
        "required_skills": required_skills,
        "matched_skills": matched,
        "missing_skills": missing
    }
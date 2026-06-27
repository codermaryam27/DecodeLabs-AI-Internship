#  PROJECT 3: AI Recommendation System
#  Tech Stack Recommender — Find your best career path!
#  Intern: Maryam | Internship: DecodeLabs AI Internship
#  Dataset: raw_skills.csv

# WHAT IS A RECOMMENDATION SYSTEM?
# Think of Netflix: you like Action movies, so it shows you more Action.
# Same idea here: you enter your skills, the system finds the BEST matching
# job roles and tech tools for you — ranked by how well you match!

import pandas as pd

print("=" * 60)
print("   PROJECT 3: Tech Stack Recommender — DecodeLabs AI")
print("=" * 60)

# STEP 1: LOAD THE DATASET

print("\n STEP 1: Loading skill dataset (raw_skills.csv)...")

df = pd.read_csv("raw_skills.csv")

print(f"    Dataset loaded! {len(df)} skills mapped to job roles.")
print(f"\n   Available job roles in our database:")
roles = df['job_role'].unique()
for i, role in enumerate(roles, 1):
    print(f"   {i}. {role}")


# STEP 2: TAKE USER INPUT

print("\n" + "=" * 60)
print("    Let's find YOUR perfect tech stack!")
print("=" * 60)

print("\n   Enter your skills one by one.")
print("   (Examples: python, figma, sql, react, machine learning)")
print("   Type 'done' when finished.\n")

user_skills = []
while True:
    skill = input("   Enter a skill: ").lower().strip()
    if skill == "done":
        break
    elif skill == "":
        print("     Please type a skill or 'done' to finish.")
        continue
    else:
        user_skills.append(skill)
        print(f"    Added: {skill}")

if not user_skills:
    print("\n     No skills entered. Using demo skills: ['python', 'machine learning']")
    user_skills = ["python", "machine learning"]

print(f"\n    Your skills: {', '.join(user_skills)}")


# STEP 3: MATCH SKILLS (Similarity Scoring)

print("\n STEP 3: Matching your skills to job roles...")

# HOW SCORING WORKS:
# For each skill in the dataset, we check if the user mentioned it.
# If yes → that job role gets +1 point.
# The job role with the most points = BEST MATCH.

role_scores = {}   # stores points for each job role
role_info = {}     # stores details for each job role

for _, row in df.iterrows():
    dataset_skill = row['skill'].lower()
    job_role = row['job_role']

    # Check if this dataset skill matches any user skill
    for user_skill in user_skills:
        if user_skill in dataset_skill or dataset_skill in user_skill:
            # Give this job role a point!
            role_scores[job_role] = role_scores.get(job_role, 0) + 1

            # Save the role's info (tools, platforms, salary)
            if job_role not in role_info:
                role_info[job_role] = {
                    "tools": row['tools'],
                    "platforms": row['platforms'],
                    "salary": row['salary_range']
                }


# STEP 4: RANK AND DISPLAY RECOMMENDATIONS

print("\n STEP 4: Your Personalized Recommendations...\n")

if not role_scores:
    print("    No matches found for your skills in our database.")
    print("    Try common skills like: python, sql, figma, react, machine learning")
else:
    # Sort roles by score (highest first) — this is the "ranking"
    sorted_roles = sorted(role_scores.items(), key=lambda x: x[1], reverse=True)

    total_skills = len(user_skills)

    print("   " + "─" * 54)
    for rank, (role, score) in enumerate(sorted_roles, 1):
        match_percent = min(int((score / total_skills) * 100), 100)
        info = role_info[role]
        tools_list = info['tools'].replace(';', ', ')
        platforms_list = info['platforms'].replace(';', ', ')

        print(f"\n    RANK #{rank}: {role}")
        print(f"    Match Score:   {score}/{total_skills} skills matched ({match_percent}% fit)")
        print(f"     Tools to Learn: {tools_list}")
        print(f"     Platforms:      {platforms_list}")
        print(f"    Salary Range:   ${info['salary']} USD/year")
        print("   " + "─" * 54)

    # Best match summary
    best_role = sorted_roles[0][0]
    best_info = role_info[best_role]

    print(f"\n YOUR BEST CAREER PATH: {best_role}")
    print(f"\n   Start learning these tools today:")
    for tool in best_info['tools'].split(';'):
        print(f"   → {tool.strip()}")


# STEP 5: LEARNING ROADMAP (Bonus Feature!)

print("\n BONUS: Quick Learning Roadmap for Your Top Match")
print("   " + "─" * 40)
print("   Week 1-2  →  Master the core programming language")
print("   Week 3-4  →  Build 1 small project with your tools")
print("   Month 2   →  Upload projects to GitHub")
print("   Month 3   →  Apply for internships / freelance gigs")
print("   Month 4+  →  Build portfolio & start job applications")

print("\n" + "=" * 60)
print("    Project 3 Complete! Recommendation System Built.")
print("=" * 60)
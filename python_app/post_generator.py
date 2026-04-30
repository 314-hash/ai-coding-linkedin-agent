from typing import Dict
from gemini_client import generate_with_gemini


def generate_post_from_calendar_item(item: Dict[str, str], day: int) -> str:
    category = item["category"]
    topic = item["topic"]

    prompt = build_gemini_prompt(day, category, topic)

    ai_post = generate_with_gemini(prompt)

    if ai_post:
        return ai_post

    return fallback_template_post(day, category, topic)


def build_gemini_prompt(day: int, category: str, topic: str) -> str:
    return f"""
You are a LinkedIn content writer for an AI Coding Assistant Specialist.

Create one high-quality LinkedIn post for this 30-day content challenge.

Content details:
Day: {day}
Category: {category}
Topic: {topic}
Niche: AI coding assistants, vibe coding, web development, automation, frontend, backend, blockchain, and AI-powered websites.

Goal:
Show proof that I can build using AI coding assistants across frontend, backend, and blockchain.

Write the post in plain English.

Post structure:
1. Strong hook in the first line.
2. Short explanation of what I built or tested.
3. Simple step-by-step workflow.
4. Mention the likely tools or stack.
5. Explain why this matters for beginners or small businesses.
6. Add a CTA asking business owners to message me if they need a website, automation, scraping tool, or AI-powered system.
7. Add relevant hashtags.

Style:
- Practical
- Clear
- Beginner-friendly
- Confident
- No fake claims
- No overhype
- No emojis unless useful
- Do not say "as an AI"
- Do not mention Gemini
- Do not repeat the same wording every time
- Make it sound natural for LinkedIn

Output only the final post.
"""


def fallback_template_post(day: int, category: str, topic: str) -> str:
    stack = detect_stack(topic)

    return f"""I built this with an AI coding assistant.

Day {day} — {category} Build

Today’s topic:

{topic}

My workflow:

1. Define the project goal
2. Ask AI to create the file structure
3. Generate the first working version
4. Test the output
5. Fix errors with AI help
6. Improve the design or logic
7. Save the result as proof

Stack / tools:
{stack}

This is part of my 30-day challenge to prove that I can build frontend, backend, and blockchain projects using AI-assisted development.

If you need a website, automation system, web scraping tool, or AI-powered business project, message me.

#AICoding #VibeCoding #AIWebsite #WebDevelopment #Frontend #Backend #Blockchain #PythonAutomation #CodingAssistant #AIForBusiness
"""


def detect_stack(topic: str) -> str:
    lower = topic.lower()
    stacks = []

    if "react" in lower:
        stacks.append("React")
    if "html" in lower:
        stacks.append("HTML")
    if "css" in lower:
        stacks.append("CSS")
    if "tailwind" in lower:
        stacks.append("Tailwind CSS")
    if "node" in lower or "express" in lower:
        stacks.append("Node.js / Express")
    if "python" in lower or "flask" in lower:
        stacks.append("Python")
    if "playwright" in lower:
        stacks.append("Playwright")
    if "mongodb" in lower:
        stacks.append("MongoDB")
    if "postgresql" in lower:
        stacks.append("PostgreSQL")
    if "solidity" in lower:
        stacks.append("Solidity")
    if "web3" in lower:
        stacks.append("Web3.js")
    if "hardhat" in lower:
        stacks.append("Hardhat")
    if "jwt" in lower:
        stacks.append("JWT Authentication")
    if "stripe" in lower:
        stacks.append("Stripe")
    if "graphql" in lower:
        stacks.append("GraphQL")

    stacks.append("AI coding assistant")

    return ", ".join(stacks)
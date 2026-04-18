from groq import Groq
import json
import re
from tools import calculator, weather
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Available tools
TOOLS = {
    "calculator": calculator,
    "weather": weather
}


def run_agent(user_input):
    # Improved prompt
    prompt = f"""
You are an AI agent.

Choose the correct tool:
- calculator → for math expressions
- weather → for weather queries

Return ONLY valid JSON.
Do NOT include any explanation or text.

Output format:
{{
  "tool": "tool_name",
  "input": "input_for_tool"
}}

User: {user_input}
"""

    try:
        # Call Groq model (UPDATED MODEL ✅)
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        content = response.choices[0].message.content

        # Extract JSON safely
        json_match = re.search(r'\{.*\}', content, re.DOTALL)

        if not json_match:
            return {
                "status": "error",
                "message": "No valid JSON found",
                "raw_output": content
            }

        decision = json.loads(json_match.group())

        tool_name = decision.get("tool")
        tool_input = decision.get("input")

        # Input validation
        if not tool_input:
            return {
                "status": "error",
                "message": "Invalid or empty input"
            }

        # Normalize input
        if isinstance(tool_input, str):
            tool_input = tool_input.strip()

        if tool_name == "weather":
            tool_input = tool_input.title()

        # Tool validation
        if tool_name not in TOOLS:
            return {
                "status": "error",
                "message": "Invalid tool selected"
            }

        # Execute tool
        result = TOOLS[tool_name](tool_input)

        return {
            "status": "success",
            "tool_used": tool_name,
            "input": tool_input,
            "output": result
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
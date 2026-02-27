# agent.py

import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
if not client:
    raise ValueError("OPENAI_API_KEY not set in environment")
def plan_task(user_prompt):

    system_prompt = """
You are an AI OS Agent.

Available tools:
1. send_email(to, subject, body)
2. open_application(app_name)
3. search_product(query)
4. open_file(file_path)
5. read_file(file_path)
6. list_files(path)

Return ONLY JSON:
{
  "tool": "",
  "arguments": {}
}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0
    )

    try:
        return json.loads(response.choices[0].message.content.strip())
    except:
        return {"tool": "error", "arguments": {}}
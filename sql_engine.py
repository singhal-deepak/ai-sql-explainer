import ollama

def explain_sql(sql_text):

    if len(sql_text) > 3000:
        return "SQL too large. Please submit a smaller query."

    prompt = f"""
You are a senior data engineer.

IMPORTANT RULES:
- Only analyze the SQL provided.
- Do NOT assume schema beyond what is shown.
- If a column is not visible in the query, do not invent it.
- If information is missing, say "Not enough information."

Return output EXACTLY in this format:

1. Summary:
2. Tables Used:
3. Join Logic:
4. Filters Applied:
5. Performance Considerations:
6. Index Recommendations:

SQL:
{sql_text}
"""

    response = ollama.chat(
        model="gemma:2b",
        messages=[{"role": "user", "content": prompt}],
        options={
            "temperature": 0.0,
            "num_ctx": 1024
        }
    )

    return response["message"]["content"]
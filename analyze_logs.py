import os
from groq import Groq
from fetch_logs import get_failed_logs

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def analyze_logs():
    logs = get_failed_logs()

    prompt = f"""
    You are a DevOps expert. Analyze this CI/CD pipeline failure log 
    and give a short reason + fix suggestion.
    
    Logs:
    {logs[:3000]}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    result = analyze_logs()
    print(result)

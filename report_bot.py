import openai
from pathlib import Path
from docx import Document

# ---------- CONFIG ----------
API_KEY = "sk-UQpuVHzLtvE-PVsKgqR0oQ"
BASE_URL = "https://agent.dev.hyperverge.org"
INPUT_FILE = r"E:\KTR\New folder\New folder\analysis.txt"
OUTPUT_FILE = r"E:\KTR\New folder\New folder\final_report.docx"
# ----------------------------

# Initialize OpenAI client
client = openai.OpenAI(api_key=API_KEY, base_url=BASE_URL)

# Step 1: Read the raw evaluation
if not Path(INPUT_FILE).exists():
    raise FileNotFoundError(f"{INPUT_FILE} not found. Please run evaluation first.")

raw_evaluation = Path(INPUT_FILE).read_text(encoding="utf-8")

# Step 2: Ask OpenAI to format it as a professional report
prompt = f"""
You are a professional interview report formatter.
Convert the following evaluation into a clean, structured report with:

- Title at the top
- Scores in a neat table format
- Summary section
- Clearly labeled 'Actionable Tips' as bullet points
- No markdown symbols (like ### or **)

Here is the evaluation text:
{raw_evaluation}
"""

response = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}]
)

formatted_report = response.choices[0].message.content.strip()

# Step 3: Save directly to Word file
doc = Document()
doc.add_heading("Mock Interview Evaluation Report", level=1)

for line in formatted_report.split("\n"):
    # If it looks like a score line
    if ":" in line and any(keyword in line.lower() for keyword in ["content", "structure", "clarity", "delivery"]):
        doc.add_paragraph(line)
    # Bullet points for tips
    elif line.strip().startswith(("1.", "2.", "3.", "-", "•")):
        doc.add_paragraph(line.replace("-", "").strip(), style="List Bullet")
    # Normal text
    elif line.strip():
        doc.add_paragraph(line)

doc.save(OUTPUT_FILE)
print(f"[DOCX] Report saved to {OUTPUT_FILE}")

import os
import sqlite3
import pandas as pd
import gradio as gr
from google import genai
from google.genai import types

# ============================================================================
# 1. Initialize In-Memory HR Database (Mirrors Oracle HR Schema)
# ============================================================================
conn = sqlite3.connect(":memory:", check_same_thread=False)
cur = conn.cursor()

cur.executescript("""
    CREATE TABLE departments (
        department_id   INTEGER PRIMARY KEY,
        department_name TEXT NOT NULL
    );

    CREATE TABLE employees (
        employee_id   INTEGER PRIMARY KEY,
        first_name    TEXT NOT NULL,
        last_name     TEXT NOT NULL,
        salary        REAL NOT NULL,
        department_id INTEGER,
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
    );

    INSERT INTO departments VALUES (60, 'IT');
    INSERT INTO departments VALUES (80, 'Sales');
    INSERT INTO departments VALUES (90, 'Executive');

    INSERT INTO employees VALUES (100, 'Steven', 'King', 24000.00, 90);
    INSERT INTO employees VALUES (101, 'Neena', 'Kochhar', 17000.00, 90);
    INSERT INTO employees VALUES (103, 'Alexander', 'Hunold', 9000.00, 60);
    INSERT INTO employees VALUES (145, 'John', 'Russell', 14000.00, 80);
""")
conn.commit()


def get_employees_df() -> pd.DataFrame:
    """Fetches the current state of EMPLOYEES joined with DEPARTMENTS."""
    query = """
        SELECT 
            e.employee_id AS "Employee ID",
            e.first_name || ' ' || e.last_name AS "Full Name",
            d.department_name AS "Department",
            ROUND(e.salary, 2) AS "Salary ($)"
        FROM employees e
        JOIN departments d ON e.department_id = d.department_id
        ORDER BY e.employee_id
    """
    return pd.read_sql_query(query, conn)


# ============================================================================
# 2. Converted Stored Procedure as a Gemini AI Tool
# ============================================================================
def give_dept_raise(p_emp_id: int, p_pct: float) -> str:
    """Increases an employee's salary by a percentage and returns their department name and new salary.

    Args:
        p_emp_id: The unique numeric ID of the employee (e.g., 100, 101, 103, 145).
        p_pct: The percentage raise to apply (must be between -50 and 100).
    """
    if not (-50 <= p_pct <= 100):
        return "Error: Percentage raise must be between -50% and 100%."

    cur.execute(
        "UPDATE employees SET salary = salary * (1 + ? / 100.0) WHERE employee_id = ?",
        (p_pct, p_emp_id),
    )
    if cur.rowcount == 0:
        return f"Error: Employee ID {p_emp_id} was not found."

    conn.commit()

    cur.execute(
        """
        SELECT d.department_name, e.first_name || ' ' || e.last_name, ROUND(e.salary, 2)
        FROM employees e
        JOIN departments d ON e.department_id = d.department_id
        WHERE e.employee_id = ?
        """,
        (p_emp_id,),
    )
    row = cur.fetchone()
    return f"{row[0]} ({row[1]}) -> New Salary: ${row[2]:,.2f}"


# ============================================================================
# 3. Gemini AI Agent Execution
# ============================================================================
def ask_hr_assistant(user_message: str, api_key_input: str):
    api_key = api_key_input.strip() or os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        return (
            "⚠️ Please enter your **Gemini API Key** above (or set `GEMINI_API_KEY` in your environment).",
            get_employees_df(),
        )

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_message,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are an HR Database Assistant backed by the GIVE_DEPT_RAISE stored procedure. "
                    "When asked to update an employee's salary, call the `give_dept_raise` tool using their "
                    "employee_id and percentage. Current employee IDs: 100 (Steven King), 101 (Neena Kochhar), "
                    "103 (Alexander Hunold), 145 (John Russell). Summarize the result clearly."
                ),
                tools=[give_dept_raise],
                temperature=0.1,
            ),
        )
        return response.text, get_employees_df()
    except Exception as e:
        return f"❌ Error: {str(e)}", get_employees_df()


# ============================================================================
# 4. Gradio Web Interface
# ============================================================================
with gr.Blocks(title="Oracle PL/SQL to Gemini AI Demo", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🤖 Oracle PL/SQL (`GIVE_DEPT_RAISE`) → Gemini AI Live Demo
        Interact with the converted Oracle `GIVE_DEPT_RAISE` stored procedure using plain English.
        """
    )

    api_key_box = gr.Textbox(
        label="Gemini API Key (Leave blank if GEMINI_API_KEY is already set in environment)",
        placeholder="AIzaSy...",
        type="password",
    )

    with gr.Row():
        with gr.Column(scale=1):
            prompt_input = gr.Textbox(
                label="Natural Language Command",
                placeholder="e.g., Give Steven King (ID 100) a 10% salary raise.",
                lines=2,
            )
            run_btn = gr.Button("Execute AI Procedure", variant="primary")
            gr.Examples(
                examples=[
                    ["Give employee 100 a 10% raise."],
                    ["Increase Alexander Hunold's salary by 15 percent."],
                    ["Apply a 5% raise to employee ID 145."],
                ],
                inputs=prompt_input,
            )
            ai_output = gr.Markdown(label="Assistant Response")

        with gr.Column(scale=1):
            gr.Markdown("### 📊 Live `EMPLOYEES` Table")
            table_output = gr.Dataframe(value=get_employees_df(), interactive=False)

    run_btn.click(
        fn=ask_hr_assistant,
        inputs=[prompt_input, api_key_box],
        outputs=[ai_output, table_output],
    )

if __name__ == "__main__":
    demo.launch()

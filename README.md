# PLSQL-Procedure-to-Python-AI-Files
PLSQL Procedure to Python AI Files
# Oracle PL/SQL to Gemini AI: `GIVE_DEPT_RAISE`

[![Open In Colab](https://google.com)](https://google.com<your-username>/<your-repo>/blob/main/<your-notebook.ipynb>)

An end-to-end database modernization and AI integration project demonstrating how an **Oracle PL/SQL Stored Procedure (`GIVE_DEPT_RAISE`)** developed in Oracle FreeSQL is translated and powered by **Google Gemini (`google-genai`)** using **Google AI Studio** and **Google Colab**.

---

## 📌 Project Overview
- **Source Logic:** Oracle PL/SQL stored procedure (`GIVE_DEPT_RAISE`) that updates an employee's salary by a given percentage and retrieves their department name using `EMPLOYEES` and `DEPARTMENTS` tables.
- **AI Integration:** Uses Google AI Studio and the `google-genai` Python SDK (`gemini-2.5-flash`) to convert PL/SQL business logic into executable Python code and enable natural-language database operations.
- **Sandbox Testing:** Includes an in-memory SQLite simulation in Google Colab so anyone can test the logic without needing a live Oracle server.

---

## 📂 Repository Structure
```text
├── sql/
│   ├── schema_setup.sql       # CREATE TABLE scripts for EMPLOYEES and DEPARTMENTS
│   └── give_dept_raise.sql    # Original Oracle PL/SQL stored procedure
├── notebooks/
│   └── give_dept_raise_ai.ipynb # Google Colab notebook with Gemini AI integration
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

---

## 🚀 How to Run

### Option 1: Run Instantly in Google Colab (Recommended)
1. Click the **Open in Colab** badge at the top of this page.
2. In Colab, open the **Secrets (🔑)** tab on the left sidebar and add a secret named `GEMINI_API_KEY` with your Google AI Studio API key.
3. Run all cells (`Runtime -> Run all`).

### Option 2: Run Locally
1. **Clone the repository:**
   ```bash
   git clone https://github.com<your-username>/<your-repo>.git
   cd <your-repo>
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Set your API key:**
   - **Windows (Command Prompt):** `set GEMINI_API_KEY=your_api_key_here`
   - **Linux/macOS:** `export GEMINI_API_KEY="your_api_key_here"`
4. **Execute the script or notebook.**

---

## 💡 Sample Output
When executing `GIVE_DEPT_RAISE` for Employee ID `100` with a `10%` raise:
```text
Executive -> New Salary: 26400.0
```

---

## 🔒 Security Note
API keys are never hardcoded in this repository. Always use **Colab Secrets** or environment variables (`GEMINI_API_KEY`) when running the code.

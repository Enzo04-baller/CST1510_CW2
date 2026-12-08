# CST1510_CSW2

# COVID-19 Data App

CST1510 - Software Development Project
Coursework 2 | Academic Year 2026/27

## 1. Project Overview

A Python and Streamlit application for exploring historical
COVID-19 data across different countries.

## 2. Main Features
**Data Source:** Historical COVID-19 statistics from the disease.sh API:
https://disease.sh/v3/covid-19/countries

The dataset contains 231 records, including country,
continent, cases, deaths, recoveries, tests,
population and active cases.

- User registration and login
- Password hashing using bcrypt
- COVID-19 country data search and sorting
- Interactive dashboard and continent filtering
- SQLite database management
- Create, read, update and delete records
- AI assistant powered by Groq
- Protected pages and session management

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- SQLite
- bcrypt
- Requests
- Groq API
- Git and GitHub

## 4. Installation

Clone the repository:

```bash
git clone https://github.com/Enzo04-baller/CST1510_CW2.git
cd CST1510_CW2
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 5. Database Setup

Initialise the SQLite database:

```bash
python load_data.py
```
To fetch the dataset again:

```bash
python fetch_data.py
```

Reloading the data replaces the existing COVID-19 records.

## 6. API Key Configuration

Create a Groq API key at:
https://console.groq.com/keys

Copy the example configuration file to:

`.streamlit/secrets.toml`

Add your own API key:

```toml
AI_API_KEY = "your_groq_api_key_here"
```

Never upload the real secrets.toml file to GitHub.

## 7. Running the Application

```bash
python -m streamlit run main.py
```

Open http://localhost:8501 in your browser.

Register an account and log in to access the application.

## 8. Project Structure

```text
CST1510_CW2/
├── app_model/
│   ├── __init__.py
│   ├── ai.py
│   ├── covid_data.py
│   ├── db.py
│   ├── records.py
│   ├── schema.py
│   ├── session.py
│   └── users.py
├── DATA/
│   └── raw.csv
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_AI_Assistant.py
├── .streamlit/
│   └── secrets.toml.example
├── .gitignore
├── auth.py
├── fetch_data.py
├── load_data.py
├── main.py
├── test.py
├── requirements.txt
└── README.md
```

## 9. Testing

Manual testing covers:

- User registration
- Duplicate username validation
- Password validation
- Successful and unsuccessful login
- Protected page access
- Country search
- Dashboard filtering
- Adding, updating and deleting records
- AI assistant responses
- Clearing chat history and logout

## 10. Security

Passwords are hashed using bcrypt.
SQL queries use parameterised values.
API keys and local database files are excluded from GitHub
using .gitignore.

## 11. Limitations

The COVID-19 dataset contains historical data rather than
live statistics. The AI assistant requires an internet
connection and a valid Groq API key.

AI-generated responses may contain inaccuracies and should
not be treated as medical advice.

## 12. Acknowledgements

[Describe the course materials and generative AI tools
used during development honestly.]

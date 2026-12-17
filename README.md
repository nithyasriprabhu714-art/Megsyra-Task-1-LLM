# Task 1 – LLM Powered AI Application

## Objective
To develop a Python-based AI application that uses a Large Language Model (LLM) to understand user questions and generate meaningful responses.

## Technologies Used
- Python
- Google Gemini API
- Google GenAI SDK
- Python Dotenv

## Features
- Accepts questions from users.
- Uses Gemini AI to generate responses.
- Provides clear and structured answers.
- Handles API errors.

## Project Structure
```text
Task_1_LLM_Application/
├── task1.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    └── task1_output.png
```

## Installation

```bash
python -m pip install -r requirements.txt
```

## Configuration
Add your Gemini API key to the main project's `.env` file:

```text
GEMINI_API_KEY=your_api_key
```

Never upload your actual API key.

## Run the Application

```bash
python task1.py
```

## Sample Test
Question: Explain three real-world applications of Artificial Intelligence.

Expected result: Gemini generates an informative response.

## Outcome
Successfully developed and tested an LLM-powered AI application using Python and the Gemini API.
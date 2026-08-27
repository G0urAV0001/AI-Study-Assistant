# 🤖 AI Study Assistant

> An AI-powered Python application that helps students understand concepts, learn through examples, and test their knowledge using Google Gemini.

## 📌 Module 5 - AI Tools & Mini Project

### 🎯 Project Overview

The **AI Study Assistant** is a beginner-friendly AI application developed using Python and Google's Gemini API.

The application allows students to ask questions about technical or academic topics and receive an AI-generated response containing a simple explanation, key points, an example, and a practice question.

This project demonstrates how AI tools can be integrated into a Python application to support **learning, coding, research, and productivity**.

---

## ✨ Features

- 🤖 AI-powered question answering
- 📚 Beginner-friendly explanations
- 💡 Key points for every topic
- 🔎 Real-world or programming examples
- 📝 Practice questions for self-assessment
- 🔄 Multiple questions in one session
- ⌨️ Natural-language user input
- 🚪 `exit` command to close the application
- ⚠️ Empty-input validation
- 🛡️ Error handling
- 🔐 Secure API key handling

---

## 🧠 How It Works

```text
```text
              USER
                │
                ▼
        Enter Study Question
                │
                ▼
        Python Application
                │
                ▼
          Google Gemini
                │
                ▼
        AI Generated Response
                │
        ┌───────┼────────┐
        ▼       ▼        ▼
   Explanation  Example  Key Points
                │
                ▼
        Practice Question

🛠️ Technologies Used
Technology	Purpose
Python	Application development
Google Gemini API	AI-generated responses
Google GenAI SDK	Gemini API integration
Visual Studio Code	Development environment
Git & GitHub	Version control and project sharing
🤖 AI Tools Explored
ChatGPT

Used for:

Coding assistance
Explaining programming concepts
Generating project ideas
Improving prompts
Debugging and learning
Google Gemini

Used for:

Research
Concept explanations
AI-powered application development
Study assistance
Generating educational responses
Microsoft Copilot

Explored for:

Research
Productivity
AI-assisted tasks
Understanding different AI capabilities
🧩 Prompt Engineering

During this project, I learned that clear and specific prompts generally produce more useful AI responses.

Example of a basic prompt
Tell me about Python.
Improved prompt
Explain Python variables to a beginner.

Include:
1. A simple definition
2. Three examples
3. Common mistakes
4. A small Python program
5. Three practice questions

Use simple language.
A good prompt can include:
🎯 A clear goal
📖 Relevant context
📋 Specific instructions
📝 Desired output format
💻 Example Usage

Run the application:

============================================================
                 AI STUDY ASSISTANT
============================================================

Ask me anything you want to learn!

What would you like to learn?
> Explain supervised learning

The application generates a structured response containing:

Simple Explanation:
...

Key Points:
1. ...
2. ...
3. ...

Example:
...

Practice Question:
...
🚀 How to Run
1. Install Python

Make sure Python 3 is installed on your computer.

Check your Python version:

python --version
2. Clone the repository
git clone https://github.com/G0urAV0001/AI-Study-Assistant.git

Move into the project folder:

cd AI-Study-Assistant
3. Install the required package
pip install -r requirements.txt
4. Set the Gemini API key

For Windows PowerShell:

$env:GEMINI_API_KEY="YOUR_API_KEY"

⚠️ Never share your API key or upload it to GitHub.

5. Run the application
python ai_study_assistant.py
🔐 Security

The Gemini API key is not stored directly in the Python source code.

The application reads the key from the GEMINI_API_KEY environment variable.

The .gitignore file helps prevent sensitive files and unnecessary Python files from being committed to the repository.

Never commit or publish API keys.

📚 Learning Outcomes

Through this project, I learned:

How AI tools can assist with coding
How AI can support research and productivity
Basic prompt engineering
How to integrate an AI API with Python
How to work with environment variables
How to handle user input
How to implement input validation
How to handle API errors
How to build an AI-powered application
How to use Git and GitHub
How to protect API credentials
🔮 Future Improvements

The project can be further improved by adding:

🖥️ Graphical User Interface (GUI)
🎓 Subject-specific study modes
🧠 AI-generated quizzes
📊 Study progress tracking
💬 Conversation history
📖 Personalized study plans
🔊 Text-to-speech support
🌐 Web-based interface
📂 Project Structure
AI-Study-Assistant/
│
├── .gitignore
├── README.md
├── ai_study_assistant.py
└── requirements.txt
📊 Project Status

✅ Completed

Developed as part of Module 5 - AI Tools & Mini Project.

👨‍💻 Author

Gourav

Built as part of my learning journey in Python, AI, and Machine Learning.

# Task Manager

A Python-based task management application with:
- Task scheduling and storage using Pydantic models
- MongoDB and SQLite support for persistent storage
- Calendar visualization using Streamlit and FullCalendar.js
- Google Generative AI integration for natural language task creation

## Features
- Add, list, and search tasks
- Store tasks in MongoDB or SQLite
- Visualize tasks on a calendar with tooltips
- Create tasks from natural language queries using AI

## Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/Akshay-hub-007/task-manager.git
   cd task-manager
   ```
2. Create and activate a Python virtual environment:
   ```bash
   python -m venv myvenv
   myvenv\Scripts\activate  # On Windows
   source myvenv/bin/activate  # On Linux/Mac
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables in a `.env` file (for Google AI keys, DB config, etc).

## Usage
- Run the main application:
  ```bash
  python task.py
  ```
- Start the Streamlit calendar UI:
  ```bash
  streamlit run st.py
  ```

## File Structure
- `task.py` - Main logic for task creation and workflow
- `task_collection.py` - Task and collection models
- `db_task.py` - Database integration (SQLite)
- `db.py` - Database integration (MongoDB)
- `st.py` - Streamlit calendar visualization
- `.gitignore` - Files to exclude from git
- `requirements.txt` - Python dependencies

## Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

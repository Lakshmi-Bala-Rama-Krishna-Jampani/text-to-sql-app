# Text to SQL LLM App

A Streamlit-based web application that uses Google's Gemini AI to convert natural language questions into SQL queries and execute them on a SQLite database. This app demonstrates the power of LLMs in making database queries accessible through conversational interfaces.

## Features

- 💬 **Natural Language Interface**: Ask questions in plain English
- 🤖 **AI-Powered SQL Generation**: Uses Google Gemini 2.5 Flash to convert questions to SQL
- 🗄️ **SQLite Database Integration**: Works with a student database
- 📊 **Smart Result Display**: Automatically formats query results (tables, lists, or single values)
- 🔍 **Query Extraction**: Intelligently extracts SQL from AI responses
- ⚡ **Auto-initialization**: Automatically creates database with sample data if it doesn't exist

## Prerequisites

- Python 3.10 or higher
- Google API Key for Gemini AI
- pip (Python package manager)

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd "Text to SQL LLM App along with Quering SQL database"
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables:**
   - Create a `.env` file in the project root directory
   - Add your Google API Key:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```
   - You can get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

## Usage

1. **Start the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser:**
   - The app will automatically open in your default browser
   - If not, navigate to `http://localhost:8501`

3. **Use the application:**
   - Type your question in natural language (e.g., "How many students are there?", "Show me all students in class 10")
   - Click "Ask the Question" button
   - View the SQL query result

## Database Schema

The application uses a SQLite database (`student.db`) with the following structure:

**Table: STUDENT**
- `NAME` (VARCHAR(25)) - Student name
- `CLASS` (VARCHAR(25)) - Class number
- `SECTION` (VARCHAR(25)) - Section letter
- `MARKS` (INT) - Student marks

### Sample Data

The database is automatically initialized with sample data:
- John, Class 10, Section A, Marks: 90
- Jane, Class 10, Section B, Marks: 85
- Jim, Class 10, Section C, Marks: 80
- Jill, Class 10, Section D, Marks: 75
- Jack, Class 10, Section E, Marks: 70

## Example Questions

You can ask questions like:
- "How many entries of records are present?"
- "Tell me all the students studying in class 10"
- "Display top 2 records"
- "Show me students with marks above 80"
- "What is the average marks?"
- "List all students in section A"

## Project Structure

```
Text to SQL LLM App along with Quering SQL database/
├── app.py                 # Main Streamlit application
├── sql.py                 # Database initialization script (optional)
├── student.db             # SQLite database file (auto-generated)
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── .env                  # Environment variables (create this)
└── venv/                 # Virtual environment (optional)
```

## Dependencies

- `streamlit` - Web application framework
- `google-generativeai` - Google Gemini AI SDK
- `python-dotenv` - Environment variable management

## How It Works

1. User enters a natural language question
2. The question is sent to Google Gemini AI with a prompt that includes:
   - Database schema information
   - Examples of question-to-SQL conversions
   - Instructions to return only SQL queries
3. The AI generates a SQL query
4. The SQL query is extracted and cleaned from the AI response
5. The query is executed on the SQLite database
6. Results are displayed in a user-friendly format:
   - Single values (e.g., COUNT results) shown as success messages
   - Single column results shown as numbered lists
   - Multiple column results shown as tables

## Features Explained

### SQL Query Extraction
The app includes intelligent SQL extraction that:
- Removes markdown code blocks (```sql)
- Extracts SQL queries from mixed text responses
- Handles various SQL statement types (SELECT, INSERT, UPDATE, DELETE, etc.)
- Cleans trailing semicolons and whitespace

### Result Formatting
Results are automatically formatted based on the query output:
- **Single value**: Displayed as a highlighted success message
- **Single column, multiple rows**: Displayed as a numbered list
- **Multiple columns**: Displayed as a formatted table

### Database Auto-initialization
If `student.db` doesn't exist, the app automatically:
- Creates the database
- Creates the STUDENT table
- Inserts sample data

## Customization

### Using Your Own Database

1. Modify the `init_database()` function in `app.py` to create your own schema
2. Update the prompt variable to reflect your database structure
3. Adjust the `read_sql_query()` function if needed for different database types

### Changing the AI Model

Edit line 14 in `app.py`:
```python
model = genai.GenerativeModel("gemini-2.5-flash")
```
Replace with your preferred Gemini model.

## Troubleshooting

- **API Key Error**: Make sure your `.env` file contains a valid `GOOGLE_API_KEY`
- **Import Errors**: Ensure all dependencies are installed using `pip install -r requirements.txt`
- **Database Errors**: The app will auto-create the database, but ensure you have write permissions
- **SQL Generation Issues**: Try rephrasing your question or be more specific about the data you want

## Security Notes

⚠️ **Important**: This application is for demonstration purposes. In production:
- Add input validation and sanitization
- Implement SQL injection protection
- Use parameterized queries for user inputs
- Add authentication and authorization
- Limit database operations to read-only queries if appropriate

## License

This project is open source and available for personal and educational use.


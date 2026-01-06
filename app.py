from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
import re
import google.generativeai as genai

## Configure our API Key

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

# Function to initialize database if it doesn't exist
def init_database():
    """Create database and table with sample data if database doesn't exist"""
    db_path = "student.db"
    
    # Check if database already exists
    if os.path.exists(db_path):
        return  # Database already exists, no need to recreate
    
    # Create database and table
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create table
    table_info = """
    CREATE TABLE IF NOT EXISTS STUDENT(
        NAME VARCHAR(25), 
        CLASS VARCHAR(25),
        SECTION VARCHAR(25), 
        MARKS INT
    );
    """
    cursor.execute(table_info)
    
    # Insert sample records
    sample_data = [
        ("John", "10", "A", 90),
        ("Jane", "10", "B", 85),
        ("Jim", "10", "C", 80),
        ("Jill", "10", "D", 75),
        ("Jack", "10", "E", 70)
    ]
    
    cursor.executemany(
        "INSERT INTO STUDENT(NAME, CLASS, SECTION, MARKS) VALUES(?, ?, ?, ?)",
        sample_data
    )
    
    conn.commit()
    conn.close()

# Initialize database on app start
init_database()

# Function to extract and clean SQL query from response
def extract_sql_query(text):
    """Extract SQL query from response, removing any explanatory text"""
    # Remove markdown code blocks
    text = re.sub(r'```sql\s*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'```\s*', '', text)
    
    # Find SQL query (starts with SELECT, INSERT, UPDATE, DELETE, etc.)
    sql_pattern = r'(SELECT|INSERT|UPDATE|DELETE|CREATE|ALTER|DROP).*?;'
    match = re.search(sql_pattern, text, re.IGNORECASE | re.DOTALL)
    
    if match:
        sql = match.group(0).strip()
        # Remove trailing semicolon if multiple, keep only the last one
        sql = sql.rstrip(';') + ';'
        return sql.strip()
    
    # If no match, try to find any line that looks like SQL
    lines = text.split('\n')
    for line in lines:
        line = line.strip()
        if line.upper().startswith(('SELECT', 'INSERT', 'UPDATE', 'DELETE')):
            # Remove any trailing text after semicolon
            if ';' in line:
                sql = line[:line.index(';') + 1]
            else:
                sql = line
            return sql.strip()
    
    # If still no SQL found, return cleaned text
    return text.strip()

# Function to get SQL query from Gemini
def get_gemini_response(prompt, question):
    response = model.generate_content([prompt, question])
    sql_query = extract_sql_query(response.text)
    return sql_query

# Function to retrieve data from SQL database
def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    # Get column names
    column_names = [description[0] for description in cur.description] if cur.description else []
    conn.commit()
    conn.close()
    return rows, column_names

prompt = """
You are an expert in converting English questions to SQL Query.
The SQL database has the name STUDENT and has the following columns: NAME, CLASS, SECTION, MARKS

IMPORTANT: Return ONLY the SQL query, nothing else. No explanations, no text before or after.
Just the SQL query ending with semicolon.

For Example 1 - How many entries of records are Present?
SELECT COUNT(*) FROM STUDENT;

Example 2 - Tell me all the students studying 10 class?
SELECT * FROM STUDENT WHERE CLASS = '10';

Example 3 - Display top 2 records
SELECT * FROM STUDENT LIMIT 2;

Return ONLY the SQL query, no other text.
"""

## Streamlit App
st.set_page_config(page_title="I can retrieve any SQL Query")
st.header("Gemini App to Retrieve SQL Data")

question = st.text_input("Input: ", key="Input")
submit = st.button("Ask the Question")

if submit:
    try:
        with st.spinner("Generating SQL query..."):
            response = get_gemini_response(prompt, question)
        
        with st.spinner("Executing SQL query..."):
            data, columns = read_sql_query(response, "student.db")
        
        st.subheader("The Response is:")
        
        if data:
            num_columns = len(columns) if columns else len(data[0]) if data else 0
            
            # Single value result (COUNT, MAX, MIN, etc.)
            if num_columns == 1 and len(data) == 1:
                st.success(f"**{columns[0] if columns else 'Result'}:** {data[0][0]}")
            
            # Single column, multiple rows (like list of names)
            elif num_columns == 1:
                st.write("**Results:**")
                for i, row in enumerate(data, 1):
                    st.write(f"{i}. {row[0]}")
            
            # Multiple columns (full records) - show as table
            else:
                if columns:
                    table_data = [columns]
                else:
                    table_data = [['Column ' + str(i+1) for i in range(num_columns)]]
                
                for row in data:
                    table_data.append([str(val) for val in row])
                st.table(table_data)
        else:
            st.write("No results found.")
            
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")

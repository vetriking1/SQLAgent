# SQL Agent

An intelligent SQL query generator and executor built with Streamlit, LangChain, and MySQL. This application allows users to generate SQL queries using natural language descriptions and execute them against a MySQL database.

## 🚀 Features

- **Natural Language to SQL**: Convert plain English descriptions into MySQL queries using AI
- **Interactive Web Interface**: Built with Streamlit for an intuitive user experience
- **Query Generation**: AI-powered SQL query generation for single and multiple tables
- **Query Execution**: Execute generated queries and view results
- **Query Editing**: Modify generated queries before execution
- **Table Information**: View detailed table schemas and column information
- **Multi-table Support**: Handle queries across multiple database tables
- **CSV Import**: Import CSV data into MySQL database

## 🏗️ Architecture

The project consists of several key components:

- **`main.py`**: Main Streamlit application for single table queries
- **`sql_agent.py`**: AI-powered SQL query generation using LangChain and Ollama
- **`connecter.py`**: MySQL database connection and query execution utilities
- **`csv_to_sql.py`**: CSV data import utility for MySQL
- **`pages/1_multitable.py`**: Multi-table query interface

## 🛠️ Technologies Used

- **Frontend**: Streamlit
- **AI/ML**: LangChain, Ollama (Gemma 3:1B model)
- **Database**: MySQL
- **Data Processing**: Pandas
- **Database ORM**: SQLAlchemy

## 📋 Prerequisites

Before running this project, ensure you have:

- Python 3.8+
- MySQL Server installed and running
- Ollama installed with the Gemma 3:1B model
- Required Python packages (see Installation section)

## 🔧 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd SQLAgent
   ```

2. **Install Python dependencies**
   ```bash
   pip install streamlit langchain mysql-connector-python pandas sqlalchemy
   ```

3. **Install Ollama and download the model**
   ```bash
   # Install Ollama (follow instructions at https://ollama.ai)
   ollama pull gemma3:1b
   ```

4. **Configure database connection**
   
   Edit `connecter.py` and update the MySQL connection details:
   ```python
   conn = mysql.connector.connect(
       user='your_username',
       password="your_password",
       database='your_database_name'
   )
   ```

5. **Import sample data (optional)**
   
   If you want to use the included diabetes dataset:
   ```bash
   python csv_to_sql.py
   ```
   
   **Note**: Update the database connection details in `csv_to_sql.py` before running.

## 🚀 Usage

### Starting the Application

1. **Run the main application**
   ```bash
   streamlit run main.py
   ```

2. **Access the multi-table interface**
   ```bash
   streamlit run pages/1_multitable.py
   ```

### Using the Application

1. **Single Table Queries** (`main.py`):
   - Select a table from the dropdown
   - Enter your query description in natural language
   - Click "Create Query" to generate SQL
   - Review and optionally edit the generated query
   - Execute the query to see results

2. **Multi-table Queries** (`pages/1_multitable.py`):
   - Enter your query description for multiple tables
   - View information about all available tables
   - Generate and execute queries across multiple tables

3. **Query Examples**:
   - "Get the maximum age from the table"
   - "Show all patients with diabetes"
   - "Calculate average blood pressure by age group"

## 📁 Project Structure

```
SQLAgent/
├── main.py                 # Main Streamlit application
├── sql_agent.py           # AI query generation logic
├── connecter.py           # Database connection utilities
├── csv_to_sql.py          # CSV import utility
├── diabetes.csv            # Sample dataset
├── pages/
│   └── 1_multitable.py    # Multi-table query interface
└── README.md              # This file
```

## 🔒 Security Notes

- **Database Credentials**: Never commit database passwords to version control
- **Connection Security**: Use environment variables for sensitive information
- **Query Validation**: The application includes basic SELECT query validation

## 🐛 Troubleshooting

### Common Issues

1. **Ollama Connection Error**:
   - Ensure Ollama is running: `ollama serve`
   - Verify the model is downloaded: `ollama list`

2. **MySQL Connection Error**:
   - Check MySQL server is running
   - Verify connection credentials in `connecter.py`
   - Ensure database exists and is accessible

3. **Streamlit Port Issues**:
   - Use `streamlit run main.py --server.port 8501` to specify port

### Performance Tips

- For large datasets, consider adding database indexes
- Use appropriate WHERE clauses to limit data retrieval
- Monitor query execution time for complex operations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [LangChain](https://langchain.com/) and [Ollama](https://ollama.ai/)
- Sample data from diabetes dataset

## 📞 Support

For questions or issues:
- Create an issue in the repository
- Check the troubleshooting section above
- Review the code comments for implementation details

---

**Happy Querying! 🎯**

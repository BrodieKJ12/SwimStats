### 1. Clone the Repository

Clone the GitHub repository and open the project folder.

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Set Up MySQL

1. Open MySQL Workbench.
2. Run `setup.sql` to create the SwimStats database, tables, and sample data.
3. Make sure MySQL is running.

### 4. Set Up MongoDB

1. Create a MongoDB Atlas cluster.
2. Create a database named `SwimStats`.
3. Create the `Training_Logs` and `Race_Analyses` collections.
4. Insert the sample documents described in `mongodb_setup.md`.
5. Create the indexes described in `mongodb_setup.md`.

### 5. Configure Environment Variables

Create a `.env` file in the project folder with the following variables:

```text
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=SwimStats

MONGO_URI=your_mongodb_connection_string
MONGO_DB_NAME=SwimStats
```

Replace the example values with your own database credentials and connection string.

**Do not upload your `.env` file to GitHub.**

### 6. Run the Application

Activate your Python environment, then run:

```bash
python -m streamlit run app.py
```

Streamlit will open SwimStats in your web browser.

## MongoDB Index Testing

The file `test_mongodb.py` contains queries that use MongoDB's `explain` command with execution statistics to demonstrate index usage.

Run the tests with:

```bash
python test_mongodb.py
```
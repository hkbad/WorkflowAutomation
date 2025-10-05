import psycopg2
from psycopg2.extras import RealDictCursor
import os

# Database connection parameters
DB_HOST = os.environ.get('DB_HOST', 'localhost')  # 'db' for docker, 'localhost' for local
DB_PORT = os.environ.get('DB_PORT', '5432')
DB_NAME = os.environ.get('DB_NAME', 'workflow_db')
DB_USER = os.environ.get('DB_USER', 'postgres')  # Updated to match docker-compose
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'password')  # Updated to match docker-compose

def get_db_connection():
    """
    Create and return a database connection
    """
    try:
        print(f"Attempting to connect to database at {DB_HOST}:{DB_PORT}")
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            cursor_factory=RealDictCursor
        )
        print("Database connection successful")
        return conn
    except Exception as e:
        error_msg = f"Error connecting to database at {DB_HOST}:{DB_PORT} - {e}"
        print(error_msg)
        return None

def init_db():
    """
    Initialize the database tables
    """
    conn = get_db_connection()
    if not conn:
        return False
        
    try:
        cursor = conn.cursor()
        
        # Check if workflows table exists
        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = 'workflows'
            )
        """)
        table_exists = cursor.fetchone()['exists']
        
        if table_exists:
            # Check the data type of the id column
            cursor.execute("""
                SELECT data_type 
                FROM information_schema.columns 
                WHERE table_name = 'workflows' AND column_name = 'id'
            """)
            result = cursor.fetchone()
            
            if result and result['data_type'] == 'integer':
                # We need to migrate the table schema from integer to VARCHAR
                print("Migrating workflows table from integer to VARCHAR ID")
                
                # For simplicity in this development environment, we'll recreate the tables
                # In production, a proper migration would be needed
                cursor.execute("DROP TABLE IF EXISTS execution_logs CASCADE")
                cursor.execute("DROP TABLE IF EXISTS workflows CASCADE")
        
        # Create workflows table with VARCHAR ID
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS workflows (
                id VARCHAR(36) PRIMARY KEY,
                name VARCHAR(255) NOT NULL,
                nodes JSONB NOT NULL,
                edges JSONB NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create execution logs table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS execution_logs (
                id SERIAL PRIMARY KEY,
                workflow_id VARCHAR(36) REFERENCES workflows(id),
                node_id VARCHAR(255) NOT NULL,
                status VARCHAR(50) NOT NULL,
                input_data JSONB,
                output_data JSONB,
                error_message TEXT,
                started_at TIMESTAMP,
                finished_at TIMESTAMP,
                duration FLOAT
            )
        """)
        
        conn.commit()
        cursor.close()
        conn.close()
        print("Database initialization completed successfully")
        return True
    except Exception as e:
        print(f"Error initializing database: {e}")
        import traceback
        traceback.print_exc()
        if conn:
            conn.close()
        return False
import os

# AWS configuration
AWS_REGION = os.getenv("AWS_REGION","ap-south-1")

# S3 config
ARCHIVE_FOLDER=os.getenv("ARCHIVE_FOLDER","archive")

# PostgreSQL config
DB_HOST=os.getenv("DB_HOST", "localhost")
DB_PORT=os.getenv("DB_PORT", "5432")
DB_NAME=os.getenv("DB_NAME", "metadata_db")
DB_USER=os.getenv("DB_USER", "postgres")
DB_PASSWORD=os.getenv("DB_PASSWORD", "")

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL","INFO")
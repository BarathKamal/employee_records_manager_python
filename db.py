"""Provide database connection helpers for the application.
Connection settings are loaded from the project's configuration module.
"""

import mysql.connector
from config import DB_CONFIG

# Create and return a connection using the configured database settings.
def get_connection():
    connect = mysql.connector.connect(**DB_CONFIG)
    
    return connect

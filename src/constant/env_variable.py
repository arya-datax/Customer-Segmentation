import os
from dotenv import load_dotenv

# # Try to import load_dotenv from python-dotenv. If it's not installed,
# # raise a clear, actionable error explaining how to install it.
# try:
#     from dotenv import load_dotenv
# except Exception as e:  # broad to catch ImportError and other import-time issues
#     raise ImportError(
#         "The 'python-dotenv' package is required but not installed or failed to import.\n"
#         "Install it in your environment with:\n"
#         "    pip install python-dotenv\n\n"
#         f"Original import error: {e}"
#     )

# Load environment variables from .env file (if present)
load_dotenv()

# MongoDB Configuration
MONGO_DB_URL_KEY = "MONGODB_URL"
mongo_db_url = os.getenv(MONGO_DB_URL_KEY)

# Validate critical environment variables
if not mongo_db_url:
    raise EnvironmentError(
        f"Environment variable '{MONGO_DB_URL_KEY}' is not set. "
        f"Please create a .env file in the project root with MONGODB_URL=your_connection_string"
    )

# Optional: Other environment variables
DATABASE_NAME = os.getenv("DATABASE_NAME", "customer_segmentation_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "customers")

print(f"MongoDB URL loaded: {mongo_db_url is not None}")
print(f"Database name loaded: {DATABASE_NAME is not None}")
print(f"Collection name loaded: {COLLECTION_NAME is not None}")

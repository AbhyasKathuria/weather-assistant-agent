import os
from dotenv import load_dotenv

# Load the local .env file from the root directory of the project
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))

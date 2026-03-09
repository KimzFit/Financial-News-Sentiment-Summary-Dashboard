import os
from dotenv import load_dotenv
from pathlib import Path

dotenv_path = Path('./local.env')
load_dotenv(dotenv_path=dotenv_path)

NEWS_API_KEY= os.getenv("NEWS_API_KEY")
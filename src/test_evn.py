import os

from dotenv import load_dotenv

load_dotenv()
print("username configured:", bool(os.getenv("USERNAME")))
print("password configured:", bool(os.getenv("PASSWORD")))


from dotenv import load_dotenv
import os

load_dotenv()

print(os.environ.get("DB_NAME"))

def main() -> None:
    print("Hello from chatbi-project!")


if __name__ == "__main__":
    main()


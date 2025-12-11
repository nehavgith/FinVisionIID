import os

structure = [
    "FinVision/bot",
    "FinVision/backend",
    "FinVision/backend/models",
    "FinVision/backend/utils",
    "FinVision/webapp",
    "FinVision/db",
    "FinVision/data",
    "FinVision/tests",
]

files = [
    "FinVision/README.md",
    "FinVision/requirements.txt",
    "FinVision/main.py",
    "FinVision/bot/bot_main.py",
    "FinVision/backend/api.py",
    "FinVision/backend/portfolio_parser.py",
    "FinVision/backend/market_data.py",
    "FinVision/backend/ml_models.py",
    "FinVision/backend/rebalancing.py",
    "FinVision/webapp/app.py",
    "FinVision/db/schema.sql",
]

for folder in structure:
    os.makedirs(folder, exist_ok=True)

for file in files:
    with open(file, "w") as f:
        pass

print("Project structure created successfully!")

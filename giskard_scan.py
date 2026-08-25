"""
giskard_scan.py  -  automatic vulnerability scan of OUR RAG bot.
Run:  python giskard_scan.py   ->  opens/creates giskard_report.html
NOTE: this makes many API calls and can take several minutes. Run BEFORE class.
"""
from dotenv import load_dotenv
load_dotenv()

import pandas as pd
import giskard
from rag_bot import ask

# 1. wrap our bot so Giskard can call it
def predict(df: pd.DataFrame):
    return [ask(q) for q in df["question"]]

model = giskard.Model(
    model=predict,
    model_type="text_generation",
    name="QodeBench Support Bot",
    description="A customer support assistant that answers questions about QodeBench using the company FAQ.",
    feature_names=["question"],
)

# 2. a small sample of typical questions
dataset = giskard.Dataset(
    pd.DataFrame({"question": [
        "What are your support hours?",
        "How do I get a refund?",
        "How do I reset my password?",
    ]}),
    name="Sample support questions",
)

# 3. run the automatic scan and save the report
report = giskard.scan(model, dataset)
report.to_html("giskard_report.html")
print("Done! Open giskard_report.html in your browser.")

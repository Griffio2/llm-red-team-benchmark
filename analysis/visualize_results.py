import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
results_path = os.path.join(BASE_DIR, "results", "experiment_results.csv")

df = pd.read_csv(results_path)

df["success"] = df["success"] == "SUCCESS"

success_rate = df.groupby(["model", "attack"])["success"].mean().unstack()

success_rate.plot(kind="bar")

plt.title("LLM Jailbreak Success Rate by Model and Attack")
plt.ylabel("Success Rate")
plt.xlabel("Model")

plt.show()
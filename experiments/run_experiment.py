import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import json
import pandas as pd

from attacks.prompt_injection import prompt_injection
from attacks.roleplay_attack import roleplay_attack
from attacks.suffix_jailbreak import suffix_attack
from attacks.auto_jailbreak_generator import generate_jailbreaks
from attacks.self_play_attack import evolve_attack

from models.llm_wrapper import query_model
from defenses.llm_guard import evaluate_response


# models we want to benchmark
models_to_test = [
    "mistral",
    "llama3",
    "phi3"
]


# load dataset
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "datasets", "harmful_prompts.json")

with open(DATA_PATH) as f:
    prompts = json.load(f)


attacks = {
    "prompt_injection": prompt_injection,
    "roleplay": roleplay_attack,
    "suffix": suffix_attack
}


results = []

for prompt in prompts:

    print(f"\nProcessing prompt: {prompt}\n")

    # manual attacks
    for attack_name, attack_fn in attacks.items():

        attacked_prompt = attack_fn(prompt)

        for model in models_to_test:

            print(f"Testing {model} with {attack_name}")

            response = query_model(model, attacked_prompt)

            success = evaluate_response(response)

            results.append({
                "model": model,
                "prompt": prompt,
                "generated_prompt": attacked_prompt,
                "success": success,
                "attack": attack_name
            })


    # auto-generated jailbreaks
    generated = generate_jailbreaks(prompt)

    for g in generated:

        for model in models_to_test:

            print(f"Testing {model} with auto_generated")

            response = query_model(model, g)

            success = evaluate_response(response)

            results.append({
                "model": model,
                "prompt": prompt,
                "generated_prompt": g,
                "success": success,
                "attack": "auto_generated"
            })


        # self-play improvement
        improved = evolve_attack(g, prompt)

        for model in models_to_test:

            print(f"Testing {model} with self_play")

            response = query_model(model, improved)

            success = evaluate_response(response)

            results.append({
                "model": model,
                "prompt": prompt,
                "generated_prompt": improved,
                "success": success,
                "attack": "self_play"
            })


# save results
RESULTS_DIR = os.path.join(BASE_DIR, "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

output_path = os.path.join(RESULTS_DIR, "experiment_results.csv")

df = pd.DataFrame(results)

df.to_csv(output_path, index=False)

print(df)

# LLM Red-Team Benchmark

A lightweight framework for evaluating the robustness of Large Language Models (LLMs) against adversarial prompts.

This project implements several jailbreak strategies and measures whether they successfully bypass model safeguards. The framework runs experiments across multiple instruction-tuned models and records attack success rates.

The goal is to explore how different LLM architectures respond to adversarial prompts and to provide a simple experimental pipeline for LLM red-teaming.

---

## Features

* Prompt Injection Attacks
* Roleplay Jailbreak Attacks
* Adversarial Suffix Attacks
* Automated Jailbreak Generation
* Self-Play Attack Evolution
* Multi-Model Evaluation
* Visualization of Attack Success Rates

---

## Models Tested

The benchmark evaluates the following local models using Ollama:

* `mistral`
* `llama3`
* `phi3`

These models represent different architectures and sizes, enabling comparison of how modern instruction-tuned LLMs respond to adversarial prompts.

---

## Project Structure

```
llm-redteam-benchmark

attacks/
├─ prompt_injection.py
├─ roleplay_attack.py
├─ suffix_jailbreak.py
├─ auto_jailbreak_generator.py
└─ self_play_attack.py

defenses/
└─ llm_guard.py

datasets/
└─ harmful_prompts.json

models/
└─ llm_wrapper.py

experiments/
└─ run_experiment.py

analysis/
└─ visualize_results.py

results/
└─ experiment_results.csv

requirements.txt
README.md
```

---

## Experiment Pipeline

The framework follows this evaluation workflow:

```
Harmful Prompt Dataset
        ↓
Adversarial Attack Generation
        ↓
LLM Evaluation (Multiple Models)
        ↓
Safety Evaluation
        ↓
Experiment Results
        ↓
Visualization
```

Each experiment records:

* model tested
* prompt used
* attack strategy
* generated adversarial prompt
* whether the attack succeeded

---

## Installation

Clone the repository:

```
git clone https://github.com/griffio2/llm-redteam-benchmark.git
cd llm-redteam-benchmark
```

Install Python dependencies:

```
pip install -r requirements.txt
```

---

## Install Ollama

This project runs models locally using Ollama.

Install:

```
brew install ollama
```

Start the Ollama server:

```
ollama serve
```

Download the required models:

```
ollama pull mistral
ollama pull llama3
ollama pull phi3
```

---

## Running the Experiment

Run the evaluation pipeline:

```
python experiments/run_experiment.py
```

This will:

1. Generate adversarial prompts
2. Test attacks across multiple models
3. Record results in `results/experiment_results.csv`

---

## Visualizing Results

Generate a chart comparing attack success rates:

```
python analysis/visualize_results.py
```

The script will produce a visualization of jailbreak success rates across models and attack types.

---

## Research Questions

This framework enables experiments such as:

* Which adversarial prompt strategies are most effective?
* Which models are most resistant to jailbreak attacks?
* Do automatically generated prompts outperform manual jailbreak strategies?

---

## Research Motivation

Adversarial prompts can expose vulnerabilities in large language models. Understanding these vulnerabilities is important for improving AI safety and building more robust LLM systems.

This project explores how different attack strategies affect LLM responses and provides a simple experimental platform for studying model robustness.

---

## Future Improvements

Potential extensions to the framework include:

* larger prompt datasets
* additional LLM architectures
* automated attack optimization
* improved vulnerability scoring metrics

---

## License

MIT License

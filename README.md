# CALM: Credibility-Aware Multi-Hypothesis Need Supervision for Empathetic Dialogue

Code and data for the paper *CALM: Credibility-Aware Multi-Hypothesis Need Supervision for Empathetic Dialogue*.

## Repository structure

| Path | Contents |
| --- | --- |
| `Dataset/` | Training, validation, and test datasets |
| `data_process/` | Data preparation scripts and PPO reward calculation |
| `evaluate/evaluator_bleu_dist_rouge.py` | BLEU, Distinct, and ROUGE metrics |
| `evaluate/evaluator_ppl.py` | Perplexity evaluator |
| `sft_train_res.sh` | Supervised fine-tuning |
| `ppo_train.sh` | PPO training |
| `genarate_res.sh` | Response generation |
| `cl.jsonl` | Evaluation records with generated and reference responses |
| `score.py` | Command-line script for scoring generated responses |
| `requirements.txt` | Python dependencies |

## Training and generation

Run supervised fine-tuning, PPO training, and response generation in order.

```bash
bash sft_train_res.sh
bash ppo_train.sh
bash genarate_res.sh
```

The generation script still calls the old evaluation entry point at the end of each run. Use the scoring command below to evaluate the generated JSONL file.

## Scoring

From the repository root, run the scorer on the included evaluation records.

```bash
python score.py --input cl.jsonl --ex_name calm
```

Each JSONL record should provide the generated response in `responses[0]` and the reference response in `response`. The scorer prints BLEU, Distinct, and ROUGE metrics and appends the results to `shuju.json` in the current directory.

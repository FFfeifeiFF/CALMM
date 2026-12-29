import argparse
import json
from pathlib import Path

from evaluate import evaluator_bleu_dist_rouge


SAVE_PATH = Path(
    "./shuju.json"
)


def get_evaluate(path: str, ex_name: str) -> None:
    inferences = []
    groundtruths = []

    with open(path, "r", encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue

            record = json.loads(line)
            inferences.append(record["responses"][0])
            groundtruths.append(record["response"])

    result = evaluator_bleu_dist_rouge.dialogue_evaluation(
        inferences, groundtruths
    )

    print(f"\n--- {ex_name} ---")
    for key, value in result.items():
        print(f"{key:<10}: {value:.6f}")

    try:
        with SAVE_PATH.open("r", encoding="utf-8") as source:
            data = json.load(source)
    except FileNotFoundError:
        data = []

    data.append({ex_name: result})

    with SAVE_PATH.open("w", encoding="utf-8") as target:
        json.dump(data, target, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="清洗后的 JSONL 文件")
    parser.add_argument("--ex_name", required=True, help="实验名称")
    args = parser.parse_args()

    get_evaluate(args.input, args.ex_name)
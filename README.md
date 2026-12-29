# DEAR: A Dual-level Emotion-Aware and Need-Reasoning Framework for Empathetic Dialogue System
Data and Code Repository for “DEAR: A Dual-level Emotion-Aware and Need-Reasoning Framework for Empathetic Dialogue System”

## Directory Structure

```
.
├── data_process/              # Data processing scripts directory
│   ├── data_process_train.py  # Training data processing script
│   ├── data_process_test.py   # Test data processing script
│   ├── data_process_ppo.py    # PPO training data processing script
│   └── reward_score.py        # Reward function calculation script
│
├── dataset/                   # Dataset directory
│   ├── train_dataset.jsonl    # Training dataset
│   ├── test_dataset.jsonl     # Test dataset
│   └── valid_dataset.json     # Validation dataset
│
├── evaluate/                  # Evaluation scripts directory
│   ├── evaluator_bleu_dist_rouge.py  # BLEU, DIST, ROUGE evaluator
│   ├── evaluator_ppl.py              # Perplexity evaluator
│   ├── evaluate.py                  # evaluate file
│   └── test.json                      # Test results file
│
├── requirements.txt          # Dependency Management File
├── sft_train.sh              # SFT training script
├── ppo_train.sh              # PPO training script
└── genarate.sh               # Model generation script
```

## Main Files Introduction

### Data Processing Scripts (`data_process/`)

- **`data_process_train.py`**: 
  - Processes the training set and converts the original dialogue data into the format required for supervised fine-tuning. It organizes each sample into structured prompt-response pairs and supports reasoning-style response formats
  
- **`data_process_test.py`**: 
  - Prepares the test data for model inference. It extracts dialogue contexts and reference responses, and reformats them into the input structure required during generation.
  
- **`data_process_ppo.py`**: 
  - Constructs the data used for PPO training. It extracts information such as dialogue context, reasoning content, emotion-related information, and response targets for reinforcement
  
- **`reward_score.py`**: 
  - Defines the reward calculation logic for PPO training. It includes reward components related to response format, emotional consistency, strategy matching, and other task-specific criteria.

### Training Scripts

- **`sft_train.sh`**: 
  - Runs supervised fine-tuning. This script performs data preprocessing, launches SFT training, and can be used to obtain the initial instruction-tuned model for empathetic response generation.
  
- **`ppo_train.sh`**: 
  - Runs PPO-based reinforcement learning. This script uses the reward function defined in `reward_score.py` to further optimize the model after supervised fine-tuning.

### Generation and Evaluation Scripts

- **`genarate.sh`**: 
  - Generates model responses on the test set. The script loads the trained model, performs batch inference, and saves the generated outputs for later evaluation.

### Evaluation Tools (`evaluate/`)

- **`evaluator_bleu_dist_rouge.py`**: 
  - Implements evaluation metrics such as BLEU, DIST (diversity), ROUGE, etc.
  - Supports corpus-level and sentence-level evaluation
- **`evaluate.py`**: 
  - Calculates model perplexity
- **`test.jsonl`**
  - Example or intermediate file used during evaluation.



## Execution Commands

### Execution Order

Execute commands in the following order to complete the full training and evaluation pipeline:

```bash
# 1. SFT Training
bash sft_train.sh

# 2. Generate Test Results
bash genarate.sh
```

### Command Descriptions

#### 1. SFT Training

- ```bash
  bash sft_train_res.sh
  ```

  This step preprocesses the training data and performs supervised fine-tuning on the training set.

#### 2. PPO Training

After SFT, run PPO training:

- ```bash
  bash ppo_train.sh
  ```

  This step further optimizes the model using reward-based learning.

#### 3. Response Generation

Generate responses on the test set:

- ```bash
  bash genarate_res.sh
  ```

  The generated results will be saved for subsequent evaluation.

#### 4. Evaluation

Run the evaluation script:

- ```python
  python evaluate/evaluate.py \
    --input path/to/generated_results.jsonl \
    --ex_name experiment_name
  ```

  The script reports automatic evaluation results for the generated responses.


## Evaluation Metrics

The project supports the following evaluation metrics:
- **BLEU**: BLEU-1, BLEU-2, BLEU-3, BLEU-4
- **DIST**: DIST-1, DIST-2 (diversity metrics)
- **PPL**: Perplexity


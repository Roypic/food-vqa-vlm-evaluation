#!/usr/bin/env bash
# v2 inference: one array task per model, all 990 frozen requests, one GPU (RTX 4090, bf16).
# Usage:  sbatch --export=ALL,MODEL_DIR=/path/to/models slurm/run_v2.sbatch     (run from the repository root)
# MODEL_DIR holds local copies of the five models (folder names below). Requests: results/requests/v2_requests.jsonl.
#SBATCH --job-name=foodvqa-v2
#SBATCH --gpus=1
#SBATCH --cpus-per-task=6
#SBATCH --mem=60G
#SBATCH --time=03:00:00
#SBATCH --array=0-4
#SBATCH --output=results/slurm/v2_%A_%a.out
set -euo pipefail
export HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1 OMP_NUM_THREADS=4 VLLM_NO_USAGE_STATS=1
: "${MODEL_DIR:?set MODEL_DIR to the folder with the downloaded models}"
dirs=(Qwen2.5-VL-7B-Instruct Qwen3-VL-4B-Instruct InternVL3_5-4B SmolVLM2-2.2B-Instruct Phi-4-multimodal-instruct)
ids=(qwen2_5_vl_7b qwen3_vl_4b internvl35_4b smolvlm2_2_2b phi4_multimodal_5_6b)
fam=(qwen qwen internvl smolvlm phi4)
i=$SLURM_ARRAY_TASK_ID
mkdir -p results/predictions/v2
${PYTHON:-python} -B src/run_v2_vllm.py --input results/requests/v2_requests.jsonl \
  --output results/predictions/v2/${ids[$i]}.jsonl --model "$MODEL_DIR/${dirs[$i]}" --model-id ${ids[$i]} --family ${fam[$i]}

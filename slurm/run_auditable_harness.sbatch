#!/usr/bin/env bash
#SBATCH --job-name=food-audit-harness
#SBATCH --nodes=1
#SBATCH --gpus-per-node=rtx4090:1
#SBATCH --cpus-per-task=6
#SBATCH --mem=64G
#SBATCH --time=03:00:00
#SBATCH --array=0-3%4
#SBATCH --output=results/slurm/%x_%A_%a.out
#SBATCH --error=results/slurm/%x_%A_%a.err
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1 PYTHONUNBUFFERED=1
cd "$SLURM_SUBMIT_DIR"
models=("${QWEN25_MODEL:-Qwen/Qwen2.5-VL-7B-Instruct}" "${QWEN3_MODEL:-Qwen/Qwen3-VL-4B-Instruct}")
ids=(qwen2_5_vl_7b qwen3_vl_4b); tasks=(image_nutrition text_nutrition)
mi=$((SLURM_ARRAY_TASK_ID / 2)); ti=$((SLURM_ARRAY_TASK_ID % 2)); id="${ids[$mi]}"; task="${tasks[$ti]}"
"${FOOD_VQA_PYTHON:-python}" src/run_auditable_harness.py --model "${models[$mi]}" --model-id "$id" --input "results/main_assignment_vlm/requests/${task}__cot_rag.jsonl" --output "results/trust_harness/predictions/${id}/${task}__auditable_harness.jsonl"

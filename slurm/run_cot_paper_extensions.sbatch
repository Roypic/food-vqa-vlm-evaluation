#!/usr/bin/env bash
#SBATCH --job-name=food-cot-paper
#SBATCH --nodes=1
#SBATCH --gpus-per-node=rtx4090:1
#SBATCH --cpus-per-task=6
#SBATCH --mem=64G
#SBATCH --time=03:00:00
#SBATCH --array=0-13%4
#SBATCH --output=results/slurm/%x_%A_%a.out
#SBATCH --error=results/slurm/%x_%A_%a.err
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false PYTHONNOUSERSITE=1 PYTHONUNBUFFERED=1
cd "$SLURM_SUBMIT_DIR"
models=("${QWEN25_MODEL:-Qwen/Qwen2.5-VL-7B-Instruct}" "${QWEN3_MODEL:-Qwen/Qwen3-VL-4B-Instruct}")
ids=(qwen2_5_vl_7b qwen3_vl_4b)
tasks=(image_open image_closed image_nutrition text_nutrition image_open image_closed image_nutrition)
mi=$((SLURM_ARRAY_TASK_ID / 7)); ti=$((SLURM_ARRAY_TASK_ID % 7)); task="${tasks[$ti]}"; id="${ids[$mi]}"
if (( ti < 4 )); then method=fewshot_cot; else method=multimodal_cot; fi
"${FOOD_VQA_PYTHON:-python}" src/run_cot_paper_extensions.py --model "${models[$mi]}" --model-id "$id" --method "$method" --input "results/main_assignment_vlm/requests/${task}__baseline.jsonl" --output "results/prompt_extension/predictions/${id}/${task}__${method}.jsonl"

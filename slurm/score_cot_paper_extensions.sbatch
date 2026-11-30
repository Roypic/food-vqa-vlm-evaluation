#!/usr/bin/env bash
#SBATCH --job-name=food-cot-score
#SBATCH --nodes=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=results/slurm/%x_%j.out
#SBATCH --error=results/slurm/%x_%j.err
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
cd "$SLURM_SUBMIT_DIR"
py="${FOOD_VQA_PYTHON:-python}"
"$py" src/evaluate_assignment_vlm.py --predictions results/prompt_extension/predictions --out-dir results/prompt_extension/scored
"$py" src/summarize_prompt_extension.py
"$py" src/report_cot_paper_extensions.py

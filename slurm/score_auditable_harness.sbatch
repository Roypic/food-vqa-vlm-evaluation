#!/usr/bin/env bash
#SBATCH --job-name=food-audit-score
#SBATCH --nodes=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=results/slurm/%x_%j.out
#SBATCH --error=results/slurm/%x_%j.err
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
cd "$SLURM_SUBMIT_DIR"
"${FOOD_VQA_PYTHON:-python}" src/score_auditable_harness.py

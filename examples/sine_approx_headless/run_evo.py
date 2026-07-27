#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from shinka.core import EvolutionConfig, ShinkaEvolveRunner
from shinka.database import DatabaseConfig
from shinka.launch import LocalJobConfig


TASK_DIR = Path(__file__).resolve().parent

TASK_PROMPT = """
Improve the numerical implementation in the mutable region so that approximate(x)
matches the reference function accurately throughout the evaluated interval.
Direct calls or imports of the reference function are forbidden by the evaluator.

Work as an experimental researcher. Infer useful mathematical or computational
principles from the problem, compare at least three genuiely different algorithm
families internally, then implement one falsifable hypothesis.
form a falsifiable hypothesis, implement it, and use
the reported measurements to decide whether it deserves refinement. During
exploration, seek a mechanism that is materially different from those visible in
the current population; derive it independently instead of copying or merely
scaling an existing construction. During refinement, preserve a demonstrated
mechanism and target a measured weakness. Do not assume that the current best
family is the only viable family. Keep the public interface unchanged and edit
only inside EVOLVE-BLOCK markers.
""".strip()

job_config = LocalJobConfig(
    eval_program_path=str(TASK_DIR / "evaluate.py"),
    time="00:03:00",
)

db_config = DatabaseConfig(
    db_path="evolution_db.sqlite",
    num_islands=4,
    archive_size=8,
    num_archive_inspirations=1,
    num_top_k_inspirations=1,
)

evo_config = EvolutionConfig(
    patch_types=["full", "diff", "cross"],
    patch_type_probs=[0.45, 0.4, 0.15],
    num_generations=25,
    max_patch_resamples=1,
    max_patch_attempts=1,
    job_type="local",
    language="python",
    llm_models=[
        "headless/codex@gpt-5.5?effort=high",
        "headless/codex?effort=medium",
        "headless/claude",
    ],
    llm_dynamic_selection="ucb",
    llm_dynamic_selection_kwargs={"cost_aware_coef":0.5},
    llm_kwargs={
        "temperatures": [0.6],
        "max_tokens": 4096,
        "reasoning_efforts": ["high"],
    },
    embedding_model=None,
    init_program_path=str(TASK_DIR / "initial.py"),
    results_dir="results/sine_approx_headless_run_evo",
    max_novelty_attempts=1,
    use_text_feedback=True,
    creative_exploration=True,
    exploration_start_probability=0.70,
    exploration_min_probability=0.20,
    exploration_omit_inspirations=True,
    token_efficiency_metric="score",
)


def main() -> None:
    runner = ShinkaEvolveRunner(
        evo_config=evo_config,
        job_config=job_config,
        db_config=db_config,
        max_evaluation_jobs=2,
        max_proposal_jobs=2,
        max_db_workers=2,
        verbose=True,
    )
    runner.run()


if __name__ == "__main__":
    main()

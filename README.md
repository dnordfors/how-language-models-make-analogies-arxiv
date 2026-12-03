# Reproduction package

For "How Language Models Make Analogies: Their neurons keep abstract ideas apart from topics" (D. Nordfors, 2026).

- `sets/`: the neuron sets of the four archetypes and three topics the paper shows, and random twins of them, as neuron indices per layer of
  Qwen/Qwen3.8-27B.
- `texts/`: the twelve texts shown: the nine of Table 1, the French text of Figure B10, and the Chinese and the Japanese text of Table B1.
- `answers/`: the model's answers to those texts: untouched, with the archetype's set silenced, with the topic's set silenced, and with a random twin
  of each silenced; for the Chinese and the Japanese text untouched, with the archetype's set silenced and with its random twin silenced.
- `maps/`: the map of the model and the maps of the seven sets, as the figures draw them.
- `config.json`: model, revision, question, decoding and the silencing rule.
- `scripts/`, `reproduce.sh`: rebuild Table 1 from the answers (CPU), and rerun the answers (GPU, about 60 GB).

CPU: `bash reproduce.sh`

GPU: `python scripts/jobs.py --out out/jobs.jsonl --as-stored answers/answers.jsonl`, then `python scripts/run.py --jobs out/jobs.jsonl --out out/answers.jsonl`,
then `python scripts/compare_answers.py --run out/answers.jsonl --stored answers/answers.jsonl`. Without `--as-stored`, `jobs.py` writes for every text
a job with another archetype's set silenced, drawn among the sets, and where the text's topic has a set, one with another topic's.

The stored answers were made with the software of `environment.yml`; a rerun repeats them character for character on the same hardware and software,
and elsewhere can differ in wording where the model's next word is nearly tied.

License: CC BY 4.0, see `LICENSE`.

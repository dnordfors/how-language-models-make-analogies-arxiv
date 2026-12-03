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

`./reproduce.sh --cpu` rebuilds Table 1 from the stored answers and compares every entry with the paper's. No model is loaded.

`./reproduce.sh --gpu`, the default, does the same, then makes the stored answers again on the model and compares them with the stored ones,
character for character. It needs about 60 GB of GPU memory and downloads the model. Where no GPU is found, it asks whether to run the CPU part.

The stored answers were made with the software of `environment.yml`; a rerun repeats them character for character on the same hardware and software,
and elsewhere can differ in wording where the model's next word is nearly tied.

License: CC BY 4.0, see `LICENSE`.

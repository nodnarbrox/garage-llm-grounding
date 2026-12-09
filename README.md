# Garage LLM grounding lab

Brandon Davis | AI engineering portfolio

I built a garage-door manual assistant around exact-model evidence and worked on a separate weight-edit experiment to improve citation and status decisions. This public lab gives reviewers a small, runnable example of the evidence boundary, plus an optional model comparison runner.

## Run in under a minute

Requires Python 3.9 or newer. All fixture evidence is fictional. No downloads, package installation, API keys or GPU are needed for the offline check.

```sh
git clone https://github.com/nodnarbrox/garage-llm-grounding.git
cd garage-llm-grounding
python evaluate.py --output offline-results.json
python historical_results.py
```

The offline demo uses deliberately constructed proposals, including wrong models, fabricated quotes, duplicate fields and invented citations. The verifier returns the exact stored excerpt or asks for more information. The expected offline result is 5/12 proposal passes and 12/12 guarded passes. It demonstrates the verifier on these fixtures. A valid exact-model quote can still be irrelevant, and semantic correctness on real manuals needs independent review. The toy data has no real repair instructions.

## Compare live models

Start two matching llama.cpp servers with your own unedited and edited GGUF files, using identical model settings and hardware. Use distinct ports. Omit `--model` for servers where model selection is ignored or alias both as `local`.

```sh
llama-server -m baseline.gguf --alias local --port 8081
llama-server -m edited.gguf --alias local --port 8082
```

Run the following in another terminal. Each run records the raw replies and the result after the evidence check.

```sh
python evaluate.py --baseline http://127.0.0.1:8081 --edited http://127.0.0.1:8082 --seed 1 --output live-results.json
```

## Historical weight edit

On eight paired sampled runs of LFM2.5-8B-A1B, the edited checkpoint averaged 61.375 passing cases out of 80, versus 57.125 for the unedited checkpoint. The separate on-device suite measured overall task passes, including citation and status errors. These results do not establish universal hallucination elimination or gains on the real garage-manual corpus.

`historical_results.py` recomputes the reported averages from the recorded run totals. The historical model files and original holdout are not bundled. The live runner uses the public fictional fixtures with model files you supply. An independent rerun of the original experiment requires the exact historical checkpoints, dataset and runtime.

[Base model and license](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)

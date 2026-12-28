# SubMoE explorer

[![Preview of the SubMoE explorer](assets/preview.webp)](https://kim2548th.github.io/submoe-explorer/)

An interactive page in English and Thai about two models:

| Model | Size | Made for |
|---|---:|---|
| [SubMoE-Qwen4 v2](https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF) | 15.28 GB | 4 to 16 GB cards |
| [SubMoE-Inkling v1](https://huggingface.co/kim2548TH/SubMoE-Inkling-GGUF) | 7.98 GB | 8 GB cards |

**Open it:** https://kim2548th.github.io/submoe-explorer/ (add `?f=qwen` or `?f=ink` to start on one model), or download `index.html` and open it in a browser.

## Pages

- **Recipe:** which blocks of each model use 4, 3 or near 2 bits, read from the GGUF headers
- **Experts (Qwen4):** which of the 10,240 experts wake up for English, Python and Thai
- **Memory file (Inkling):** what the experimental memory file in RAM changes
- **Scores:** 1,255 exam questions, both models side by side
- **Your PC:** checks your card in the browser, shows what goes where and gives a command to copy. Nothing is sent anywhere
- **Settings:** measured commands for each card size
- **Speed:** measured speeds, card by card
- **Progress:** what works and what does not

## Where the numbers come from

Recipes are read from the headers of the GGUF files. Speeds, expert use and scores are measured; the raw results are in [submoe-splice](https://github.com/KIM2548TH/submoe-splice). "Your PC" estimates what fits from file sizes and never calculates a speed.

## Change the page

Edit `src/page.html` or `src/data.json`, then run `python3 build.py`.

## Credits

Model files are spliced from GGUF files by ISTA-DASLab (GSQ-RCO, Qwen4) and Unsloth (Qwen3 & Inkling-2-Mini). Base models are by Qwen and Thinking Machines (`thinkingmachines/Inkling-2-Mini`).

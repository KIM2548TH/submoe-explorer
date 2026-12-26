# SubMoE explorer

[![Preview of the SubMoE explorer](assets/preview.webp)](https://kim2548th.github.io/submoe-explorer/)

An interactive page about the models from [SubMoE-Splice](https://github.com/KIM2548TH/submoe-splice), in English and Thai.

- **Recipe:** which blocks of each released model use 4, 3 or about 2 bits
- **Experts:** which of the 10,240 experts wake up for English, Python and Thai
- **Your PC:** pick a card, RAM and SSD, and see where each part of the model goes
- **Settings:** the ways to run it on each card, which one is automatic, which one we suggest, and the command to copy
- **Speed:** measured speeds, card by card
- **Progress:** what works, what does not, and what is still missing

**Open it:** https://kim2548th.github.io/submoe-explorer/ or download `index.html` and open it in a browser.

## Where the numbers come from

The recipes are read from the headers of the released files. Speeds and expert use come from the [result files](https://github.com/KIM2548TH/submoe-splice/tree/main/results) in the main repo. "Your PC" estimates where data goes from file sizes. It does not calculate speeds.

## Add your card

Did you run one of the models? [Open an issue](https://github.com/KIM2548TH/submoe-splice/issues) with your card, RAM, context size, settings and tokens per second.

## Change the page

Edit `src/page.html`, then run `python3 build.py`.

## Credits

The model files are spliced from GGUF files by ISTA-DASLab (GSQ-RCO, Qwen4) and Unsloth (Qwen3). The models are by Qwen.

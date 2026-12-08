# Building LLMs from Scratch – A 30-Day Journey

This repository guides you through the process of building a GPT-style Large Language Model (LLM) from scratch using PyTorch. The structure and approach are inspired by the book [*Build a Large Language Model (From Scratch)*](https://www.manning.com/books/build-a-large-language-model-from-scratch) by Sebastian Raschka.

The goal is to understand every piece of a modern LLM by writing it yourself: from raw text and tokenization, through attention and the transformer block, to pretraining and fine-tuning. No high-level model libraries, just PyTorch.

> **Status:** Work in progress. Days are added as the journey goes on.

## What You'll Build

By the end of the 30 days you will have:

- A tokenizer pipeline (from a simple regex tokenizer up to byte-pair encoding)
- A PyTorch `Dataset`/`DataLoader` that produces input–target pairs for next-token prediction
- Self-attention, causal attention, and multi-head attention, written by hand
- A complete GPT model (embeddings, transformer blocks, layer norm, GELU, shortcut connections)
- A training loop that pretrains the model on unlabeled text and generates new text
- Loaded pretrained GPT-2 weights into your own architecture
- A model fine-tuned for text classification (spam detection)
- A model fine-tuned to follow instructions

## 30-Day Roadmap

### Week 1 – Foundations and Text Data

| Day | Topic |
|-----|-------|
| 1 | What LLMs are, the transformer architecture, and how GPT works |
| 2 | PyTorch refresher: tensors, autograd, and a simple training loop |
| 3 | Tokenizing text: a simple regex-based tokenizer |
| 4 | Converting tokens to IDs and handling special tokens (`<\|endoftext\|>`, `<\|unk\|>`) |
| 5 | Byte-pair encoding (BPE) with `tiktoken` |
| 6 | Data sampling with a sliding window and a PyTorch `DataLoader` |
| 7 | Token embeddings and positional embeddings |

### Week 2 – Attention Mechanisms

| Day | Topic |
|-----|-------|
| 8 | Why attention: the problem with modeling long sequences |
| 9 | Simplified self-attention without trainable weights |
| 10 | Self-attention with trainable weights (queries, keys, values) |
| 11 | Implementing a compact `SelfAttention` class |
| 12 | Causal attention: masking future tokens |
| 13 | Dropout in attention |
| 14 | Multi-head attention |

### Week 3 – The GPT Model and Pretraining

| Day | Topic |
|-----|-------|
| 15 | GPT architecture overview and a placeholder model |
| 16 | Layer normalization |
| 17 | Feed-forward network with GELU |
| 18 | Shortcut (residual) connections |
| 19 | The transformer block |
| 20 | Assembling the full GPT model and generating text |
| 21 | Evaluating generated text: cross-entropy loss and perplexity |

### Week 4 – Training and Fine-tuning

| Day | Topic |
|-----|-------|
| 22 | Training and validation losses on a text dataset |
| 23 | Pretraining the LLM |
| 24 | Decoding strategies: temperature scaling and top-k sampling |
| 25 | Saving/loading models and loading pretrained GPT-2 weights |
| 26 | Fine-tuning for classification: preparing the spam dataset |
| 27 | Adding a classification head and training the classifier |
| 28 | Instruction fine-tuning: formatting and batching the dataset |
| 29 | Fine-tuning on instructions and evaluating responses |
| 30 | Wrap-up and extensions (LoRA, learning-rate warmup, cosine decay, gradient clipping) |

## Repository Structure

Each day lives in its own folder with a notebook and any supporting code:

```
LLMs_from_scratch/
├── day01_intro/
├── day02_pytorch_basics/
├── ...
├── day30_wrap_up/
├── the-verdict.txt
├── requirements.txt
└── README.md
```

## Dataset

`the-verdict.txt` is *The Verdict*, a public-domain short story by Edith Wharton (about 20k characters, 5,145 GPT-2 tokens). It's small enough to train on a laptop and is used for the tokenization, data loading and pretraining days.

## Getting Started

**Prerequisites:** Python 3.10+, basic Python and some familiarity with neural networks. A GPU or Apple Silicon (MPS) helps for the training days but isn't required; everything runs on CPU, just slower.

```bash
# Clone the repo and enter this project
cd LLMs_from_scratch

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

Then open the notebooks:

```bash
jupyter notebook
```

## Resources

- Sebastian Raschka, [*Build a Large Language Model (From Scratch)*](https://www.manning.com/books/build-a-large-language-model-from-scratch), Manning, 2024
- Official book code: [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch)
- Vaswani et al., [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762), 2017
- Radford et al., [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) (GPT-2), 2019

## Acknowledgements

This project is a personal learning journey. Credit for the structure and many of the ideas goes to Sebastian Raschka and his book. If you find this useful, please support the original work.

# AI Text Normalizer: Slang to Formal Text, Honest Limits

A command line sketch that walks a pandas text column row by row, asks a language model to rewrite slang, typos and shortcuts into formal English, and overwrites the column with the result.

Write-up with honest limits: https://muhammadrauf.com/ai-text-normalizer-normalize-text-pandas/

## Honest scope

- Credit: empty, missing and non string cells pass through, low temperature, preservation rule written in the prompt, progress bar over the column.
- Without a key, slang returns stripped and the dataset is still celebrated as normalized, verified. Provider failure returns original text unmarked, verified.
- Replies are never validated: a quoted meaning flipping reply stored verbatim verified, an empty reply erases the cell verified.
- Five identical rows bill five times, already formal rows bill too, a hundred thousand character cell is sent whole, all verified. No batching, chunking, cache, dedup, dry run or resume, despite the plan.
- Original column overwritten, no status column, missing column still produces a celebrated output file. Emoji and language handling left to sampling.
- Comment text sent to a third party model with no redaction or privacy notice. Two tests, fallback only. README and licence were empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Text-Normalizer.git
cd AI-Text-Normalizer
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.pandas_wrapper comments.csv --col comment --output normalized_dataset.csv
```

## Usage

Keep your original file. Treat the output column as an unaudited draft: sample rewrites against originals, check negations and numbers, and confirm the key was actually loaded before trusting that normalization happened.

## Testing

Syntax checks passed on all three Python files on 28 December 2026. Normalizer executed directly with stubbed dependencies covering no key mode, empty, missing and non string input, quoted meaning flipping reply, provider failure, null content, empty reply, duplicates and a long cell; wrapper executed with pandas covering slang, missing values, numeric cells, missing column and formal rows. Existing test suite not run, pytest, the model library and dotenv are not installed. No live model called.

## Build order

1. Keep original column, write normalized text and status beside it.
2. Fail loudly without a key, mark failed and empty rows with counts.
3. Validate replies: quotes, length bounds, negation and number checks.
4. Deduplicate, cache, skip formal text, batch rows with identifiers.
5. Pin emoji, language and slang glossary policy explicitly.
6. Timeout, retry, cost estimate, dry run, resume, redact personal data.
7. Refuse overwriting input, detect format instead of assuming JSON.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep preservation checks and failure marking explicit in any change.

## License

MIT, see [LICENSE](LICENSE).

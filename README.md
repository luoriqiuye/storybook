# Storybook Illustrator

An AI-powered tool that generates illustrated storybooks from text stories, with consistent character and entity representation across images.

## Features

- Scene splitting from story text
- Entity extraction and normalization
- Consistent character/entity representation across images
- Style card generation for consistent illustration style
- Configurable via .env file

## Installation

```bash
# Install dependencies
pip install -e .

# Copy .env.example to .env and fill in your API keys
cp .env.example .env
```

## Usage

```bash
# Run the sample script
python scripts/run_sample.py
```

## Project Structure

```
storybook-illustrator/
├─ README.md
├─ pyproject.toml
├─ .env.example
├─ src/
│  └─ storybook_ai/
│     ├─ config/           # Configuration settings
│     ├─ schemas/          # Pydantic schemas
│     ├─ storage/          # Registry and artifact storage
│     ├─ agents/           # LLM client and prompts
│     ├─ graph/            # LangGraph workflow
│     ├─ pipelines/        # Main pipelines
│     └─ utils/            # Utility functions
├─ data/                   # Stories and outputs
└─ scripts/                # Convenience scripts
```

## Configuration

The application is configured via a `.env` file. See `.env.example` for available options.

## License

MIT

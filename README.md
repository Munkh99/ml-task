# khan-task

ML project using Jupyter notebooks.

## Setup

**1. Create and activate the conda environment**

```bash
conda env create -f environment.yml
conda activate khan-task
```

**2. Configure environment variables**

```bash
cp .env.example .env
# Edit .env with your values
```

**3. Launch Jupyter**

```bash
jupyter lab
```

## Project Structure

```
khan-task/
├── config.py                   # Pydantic settings — reads .env
├── .env.example                # Config template
├── environment.yml             # Conda environment
├── requirements.txt            # Pip dependencies
├── data/
│   ├── input/                  # Raw input data (git-ignored)
│   └── output/                 # Model outputs (git-ignored)
└── notebooks/
    └── 01_exploration.ipynb    # Data exploration starter
```

## Configuration

Settings are managed via `config.py` using [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/).
Add variables to `.env` and declare them in the `Settings` class.

```python
from config import settings

print(settings.data_dir)    # Path('data/input')
print(settings.random_seed) # 42
```

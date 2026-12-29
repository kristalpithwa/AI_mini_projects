## Setup

Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

Option 1: Run directly with the venv Python (quickest)

```bash
venv/bin/python token_counter.py
venv/bin/streamlit run text-similarity.py
```

Option 2: Activate the venv first

```bash
source venv/bin/activate
python token_counter.py
streamlit run text-similarity.py
```

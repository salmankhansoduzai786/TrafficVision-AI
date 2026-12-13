# TrafficVision AI - Run on Mac

1. Extract the ZIP and open the `TrafficVision-AI-main` folder in VS Code.
2. Open Terminal > New Terminal.
3. Run the following commands one at a time:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the Local URL shown in Terminal (usually http://localhost:8501).

If Python 3.9 has trouble installing the machine-learning or vision packages, use Python 3.11 and recreate `.venv`.

## Data integrity
Pakistan city traffic values are educational scenarios based on a US-trained traffic model; they are not live Pakistan traffic measurements. Camera and video detection need permissions, compatible video formats, and model dependencies. Downloading the repository alone does not install Python packages.

## GitHub upload
First test locally. Back up your existing repository before replacing files. GitHub's browser upload has a 25 MB per-file limit; for larger model files use GitHub Desktop or Git LFS where appropriate. Preserve the dataset/ and models/ folders.

# Windows Installation Troubleshooting

## Issue: sentence-transformers Build Error on Windows

If you see this error:
```
ERROR: Could not build wheels for sentence-transformers
```

### Solution 1: Use Pre-built Wheels (Recommended)

```bash
# Clear pip cache
pip cache purge

# Upgrade pip
python -m pip install --upgrade pip

# Install with pre-built wheels
pip install --only-binary :all: sentence-transformers
```

### Solution 2: Use requirements-simple.txt

```bash
# Use the simplified requirements file
pip install -r requirements-simple.txt

# Then install sentence-transformers separately
pip install sentence-transformers --no-build-isolation
```

### Solution 3: Install Build Tools

If you want to build from source:

1. **Install Visual C++ Build Tools:**
   - Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
   - Run installer
   - Select "Desktop development with C++"

2. **Then install:**
```bash
pip install -r requirements.txt
```

### Solution 4: Use CPU-Only PyTorch

```bash
# Uninstall torch if installed
pip uninstall torch -y

# Install CPU-only version
pip install torch --index-url https://download.pytorch.org/whl/cpu

# Then install sentence-transformers
pip install sentence-transformers
```

### Solution 5: Use Alternative Embedding Model

If sentence-transformers continues to fail, modify `backend/agents/resume_screening_agent.py`:

```python
# Replace this line:
# self.model = SentenceTransformer(EMBEDDING_MODEL)

# With this:
from sklearn.feature_extraction.text import TfidfVectorizer
self.vectorizer = TfidfVectorizer(max_features=384)
```

Then update the `generate_embeddings()` method to use TF-IDF instead.

---

## Quick Fix Steps

1. **Clear cache:**
   ```bash
   pip cache purge
   ```

2. **Upgrade pip:**
   ```bash
   python -m pip install --upgrade pip
   ```

3. **Try installation:**
   ```bash
   pip install --only-binary :all: sentence-transformers
   ```

4. **If still fails, use simple requirements:**
   ```bash
   pip install -r requirements-simple.txt
   pip install sentence-transformers --no-build-isolation
   ```

5. **If still fails, use CPU-only PyTorch:**
   ```bash
   pip install torch --index-url https://download.pytorch.org/whl/cpu
   pip install sentence-transformers
   ```

---

## Verify Installation

```bash
python -c "from sentence_transformers import SentenceTransformer; print('Success!')"
```

If this works, you're good to go!

---

## Alternative: Use Docker

If Windows installation continues to fail, use Docker:

```bash
docker run -p 8000:8000 python:3.11
# Inside container:
pip install -r requirements.txt
python main.py
```

---

## Contact Support

If none of these work:
1. Check your Python version: `python --version` (should be 3.9+)
2. Check pip version: `pip --version` (upgrade if old)
3. Try on a different machine or use WSL2 (Windows Subsystem for Linux)


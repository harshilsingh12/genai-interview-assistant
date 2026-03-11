# Quick Fix for Missing email-validator

Run this command in your backend virtual environment:

```bash
pip install email-validator==2.1.0
```

Then try running the backend again:

```bash
python main.py
```

---

If you want to reinstall everything cleanly:

```bash
pip cache purge
pip install -r requirements.txt
python main.py
```

Or use the simple version:

```bash
pip install -r requirements-simple.txt
pip install sentence-transformers --no-build-isolation
python main.py
```


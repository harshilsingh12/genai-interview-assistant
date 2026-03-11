# Windows Installation - Quick Reference

## You Encountered This Error:
```
ERROR: Could not build wheels for sentence-transformers
```

## Quick Fix (Try These in Order)

### Fix 1: Clear Cache & Upgrade Pip (30 seconds)
```bash
pip cache purge
python -m pip install --upgrade pip
pip install --only-binary :all: sentence-transformers
```

### Fix 2: Use Simple Requirements (1 minute)
```bash
pip install -r requirements-simple.txt
pip install sentence-transformers --no-build-isolation
```

### Fix 3: Use CPU-Only PyTorch (2 minutes)
```bash
pip uninstall torch -y
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install sentence-transformers
```

### Fix 4: Use Setup Script (Automated)
```bash
cd backend
setup.bat
```

---

## Files Added for Windows Support

1. **requirements-simple.txt** - Simplified dependencies
2. **setup.bat** - Automated backend setup
3. **frontend/setup.bat** - Automated frontend setup
4. **WINDOWS_SETUP.md** - Comprehensive Windows guide
5. **WINDOWS_INSTALLATION_FIX.md** - Detailed troubleshooting

---

## Recommended Approach

### Option A: Automated (Easiest)
```bash
cd backend
setup.bat
python main.py
```

### Option B: Manual with Simple Requirements
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements-simple.txt
pip install sentence-transformers --no-build-isolation
python main.py
```

### Option C: Full Manual
Follow WINDOWS_SETUP.md step-by-step

---

## What Changed

### requirements.txt (Updated)
- Downgraded numpy to 1.24.3 (compatible with Windows)
- Downgraded sentence-transformers to 2.2.0
- Added explicit torch version

### requirements-simple.txt (New)
- Minimal dependencies
- No torch (uses transformers only)
- Faster installation

### setup.bat (New)
- Automated setup for Windows
- Error handling
- Clear instructions

### Documentation (New)
- WINDOWS_SETUP.md - Complete Windows guide
- WINDOWS_INSTALLATION_FIX.md - Troubleshooting

---

## Next Steps

1. **Try Fix 1** (30 seconds)
   ```bash
   pip cache purge
   python -m pip install --upgrade pip
   pip install --only-binary :all: sentence-transformers
   ```

2. **If that fails, try Fix 2** (1 minute)
   ```bash
   pip install -r requirements-simple.txt
   pip install sentence-transformers --no-build-isolation
   ```

3. **If that fails, try Fix 3** (2 minutes)
   ```bash
   pip uninstall torch -y
   pip install torch --index-url https://download.pytorch.org/whl/cpu
   pip install sentence-transformers
   ```

4. **If all fail, see WINDOWS_INSTALLATION_FIX.md**

---

## Verify Installation

```bash
python -c "from sentence_transformers import SentenceTransformer; print('Success!')"
```

If this prints "Success!", you're ready to go!

---

## Run the Application

### Terminal 1 - Backend
```bash
cd backend
venv\Scripts\activate
python main.py
```

### Terminal 2 - Frontend
```bash
cd frontend
npm install
npm run dev
```

### Access Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## Support Resources

| Issue | File |
|-------|------|
| Installation error | WINDOWS_INSTALLATION_FIX.md |
| Setup guide | WINDOWS_SETUP.md |
| Quick start | START_HERE.md |
| General help | FAQ.md |

---

## Key Points

✅ **Updated requirements.txt** - Compatible with Windows
✅ **Created requirements-simple.txt** - Fallback option
✅ **Added setup.bat** - Automated setup
✅ **Added documentation** - Windows-specific guides
✅ **Multiple solutions** - Try different approaches

---

**You're all set! Try Fix 1 first, then proceed if needed. 🚀**


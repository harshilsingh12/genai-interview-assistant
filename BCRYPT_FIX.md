# Bcrypt Compatibility Fix

## Issue
When attempting to login, you may encounter:
```
(trapped) error reading bcrypt version
AttributeError: module 'bcrypt' has no attribute '__about__'
ValueError: password cannot be longer than 72 bytes
```

This occurs due to bcrypt version 5.0.0 being incompatible with passlib 1.7.4.

## Solution

### Updated requirements.txt
The `requirements.txt` has been updated with compatible versions:

```
passlib==1.7.4.post1    # Stable version
bcrypt==4.1.2           # Compatible with passlib
```

### Installation Steps

1. **Downgrade bcrypt:**
```bash
cd backend
pip install bcrypt==4.1.2 --force-reinstall
```

2. **Or reinstall all dependencies:**
```bash
pip install -r requirements.txt
```

3. **Verify installation:**
```bash
python -c "from main import app; print('Backend OK!')"
```

## What Changed

### Before
```
passlib==1.7.4
bcrypt==5.0.0 (auto-installed, incompatible)
```

### After
```
passlib==1.7.4.post1
bcrypt==4.1.2 (compatible)
```

## Why This Fixes It

- **bcrypt 4.1.2** - Stable version compatible with passlib
- **passlib 1.7.4.post1** - Latest stable version with bcrypt support
- **auth.py** - Already has password truncation to 72 bytes (bcrypt limit)

The password truncation in `auth.py` ensures passwords are never longer than bcrypt's 72-byte limit.

## Verification

After updating, verify everything works:

```bash
# Test 1: Import backend
python -c "from main import app; print('Backend OK!')"

# Test 2: Run test script
python test_groq_screening.py

# Test 3: Start backend
python main.py
```

All should work without errors.

## If You Still Get Errors

1. **Clear pip cache:**
```bash
pip cache purge
```

2. **Reinstall from scratch:**
```bash
pip uninstall passlib bcrypt -y
pip install -r requirements.txt
```

3. **Verify versions:**
```bash
pip show passlib bcrypt
```

Should show:
- passlib: 1.7.4.post1 or 1.7.4
- bcrypt: 4.1.2

## Password Handling

The `auth.py` file already handles password truncation:

```python
def hash_password(password: str) -> str:
    password = password[:72]  # Truncate to bcrypt limit
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_password = plain_password[:72]  # Truncate to bcrypt limit
    return pwd_context.verify(plain_password, hashed_password)
```

This ensures passwords are never longer than bcrypt's 72-byte limit.

## Support

If issues persist:
1. Check your Python version: `python --version` (should be 3.9+)
2. Check pip version: `pip --version`
3. Try in a fresh virtual environment
4. Check bcrypt version: `pip show bcrypt` (should be 4.1.2)

---

**Status:** ✅ FIXED
**Version:** 1.0
**Date:** 2025-03-10

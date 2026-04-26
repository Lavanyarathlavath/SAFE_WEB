# 2CAPTCHA.COM SETUP INSTRUCTIONS

## ✅ IMPLEMENTATION COMPLETE

The system is now integrated with 2captcha.com for automated CAPTCHA solving.

## 📋 SETUP STEPS:

### 1. Create 2captcha Account
- Go to: https://2captcha.com/
- Click "Sign Up"
- Verify your email

### 2. Add Funds
- Go to: https://2captcha.com/pay
- Add $5 (enough for 1,400+ tests)
- Cost: ~$2.99 per 1000 reCAPTCHA solves
- Estimated cost for 1,400 tests: $2-5

### 3. Get API Key
- Go to: https://2captcha.com/setting
- Copy your API key (looks like: a1b2c3d4e5f6g7h8i9j0...)

### 4. Set API Key in Terminal

**Option A: Set for current session:**
```bash
export TWOCAPTCHA_API_KEY="your_api_key_here"
```

**Option B: Set permanently (add to ~/.zshrc or ~/.bash_profile):**
```bash
echo 'export TWOCAPTCHA_API_KEY="your_api_key_here"' >> ~/.zshrc
source ~/.zshrc
```

### 5. Verify Setup
```bash
cd ~/Desktop/safe_web_project
source venv/bin/activate
python3 -c "import os; print('API Key:', os.environ.get('TWOCAPTCHA_API_KEY', 'NOT SET'))"
```

## 🚀 HOW IT WORKS:

1. Browser encounters CAPTCHA
2. System detects reCAPTCHA
3. Sends to 2captcha.com API
4. Human workers solve it (20-60 seconds)
5. Solution injected into page
6. Test continues automatically

## 💰 COST BREAKDOWN:

- reCAPTCHA v2: $2.99 per 1000 solves
- Expected CAPTCHAs in 1,400 tests: ~50-200
- Total cost: $0.15 - $0.60
- Recommended balance: $5 (safe buffer)

## ⚠️ IMPORTANT NOTES:

- Each CAPTCHA takes 20-60 seconds to solve
- 1,400 tests will take 8-12 hours (including CAPTCHA delays)
- Run overnight for best results
- System will fallback to 15-second wait if API key not set

## ✅ READY TO RUN:

Once API key is set, the system will automatically:
- Detect CAPTCHAs
- Solve them via 2captcha.com
- Continue testing without manual intervention

---

**Next Step:** Set your API key and run validation test!

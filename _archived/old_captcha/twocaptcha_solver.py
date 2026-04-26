"""
2captcha.com Integration for Automated CAPTCHA Solving
Cost: ~$2-5 for 1,400 tests
"""

import time
from selenium.webdriver.common.by import By

class TwoCaptchaSolver:
    def __init__(self, api_key):
        self.api_key = api_key
        self.solver = None
        
        if api_key and api_key != "ENTER_YOUR_API_KEY":
            try:
                from twocaptcha import TwoCaptcha
                self.solver = TwoCaptcha(api_key)
                print(f"✅ 2captcha.com initialized")
            except Exception as e:
                print(f"❌ 2captcha initialization failed: {e}")
    
    def solve_recaptcha(self, driver, page_url):
        """Solve Google reCAPTCHA v2"""
        if not self.solver:
            print("❌ 2captcha solver not initialized")
            return False
            
        try:
            # Find site key
            site_key = self._find_site_key(driver)
            if not site_key:
                print("❌ Could not find reCAPTCHA site key")
                return False
            
            print(f"🔑 Site key found: {site_key[:30]}...")
            print(f"🤖 Sending to 2captcha.com (this takes 20-60 seconds)...")
            
            # Solve via 2captcha API
            result = self.solver.recaptcha(sitekey=site_key, url=page_url)
            token = result['code']
            
            print(f"✅ Got solution token: {token[:50]}...")
            
            # Method 1: Inject into textarea
            try:
                driver.execute_script(f'''
                    var textarea = document.getElementById("g-recaptcha-response");
                    if (textarea) {{
                        textarea.innerHTML = "{token}";
                        textarea.value = "{token}";
                        textarea.style.display = "block";
                    }}
                ''')
                print("✅ Token injected into g-recaptcha-response")
            except Exception as e:
                print(f"⚠️ Injection method 1 failed: {e}")
            
            # Method 2: Trigger callback
            try:
                driver.execute_script(f'''
                    if (typeof ___grecaptcha_cfg !== 'undefined') {{
                        var clients = ___grecaptcha_cfg.clients;
                        for (var id in clients) {{
                            if (clients[id].callback) {{
                                clients[id].callback("{token}");
                            }}
                        }}
                    }}
                ''')
                print("✅ Callback triggered")
            except Exception as e:
                print(f"⚠️ Callback trigger failed: {e}")
            
            # Method 3: Submit form if present
            try:
                driver.execute_script('''
                    var forms = document.getElementsByTagName('form');
                    if (forms.length > 0) {
                        forms[0].submit();
                    }
                ''')
                print("✅ Form submitted")
            except:
                pass
            
            print(f"✅ CAPTCHA solution applied!")
            time.sleep(3)
            return True
            
        except Exception as e:
            print(f"❌ CAPTCHA solve failed: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def _find_site_key(self, driver):
        """Extract reCAPTCHA site key from page"""
        try:
            # Method 1: data-sitekey attribute
            element = driver.find_element(By.CSS_SELECTOR, "[data-sitekey]")
            return element.get_attribute("data-sitekey")
        except:
            pass
        
        try:
            # Method 2: iframe src
            iframes = driver.find_elements(By.TAG_NAME, "iframe")
            for iframe in iframes:
                src = iframe.get_attribute("src") or ""
                if "recaptcha" in src and "k=" in src:
                    return src.split("k=")[1].split("&")[0]
        except:
            pass
        
        return None

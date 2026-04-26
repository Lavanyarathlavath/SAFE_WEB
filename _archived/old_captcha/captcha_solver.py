"""
CAPTCHA Solver Service
Integrates with 2captcha.com for automated CAPTCHA solving
"""

import requests
import time
import base64
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CaptchaSolver:
    def __init__(self, api_key=None):
        self.api_key = api_key or "YOUR_2CAPTCHA_API_KEY"  # Replace with real key
        self.base_url = "http://2captcha.com"
        
    def solve_recaptcha_v2(self, driver, site_key, page_url):
        """Solve reCAPTCHA v2 using 2captcha service"""
        try:
            # Submit CAPTCHA to 2captcha
            submit_url = f"{self.base_url}/in.php"
            submit_data = {
                'key': self.api_key,
                'method': 'userrecaptcha',
                'googlekey': site_key,
                'pageurl': page_url
            }
            
            response = requests.post(submit_url, data=submit_data)
            if not response.text.startswith('OK|'):
                raise Exception(f"CAPTCHA submission failed: {response.text}")
            
            captcha_id = response.text.split('|')[1]
            
            # Wait for solution
            result_url = f"{self.base_url}/res.php"
            for _ in range(30):  # Wait up to 5 minutes
                time.sleep(10)
                result_response = requests.get(result_url, params={
                    'key': self.api_key,
                    'action': 'get',
                    'id': captcha_id
                })
                
                if result_response.text == 'CAPCHA_NOT_READY':
                    continue
                elif result_response.text.startswith('OK|'):
                    return result_response.text.split('|')[1]
                else:
                    raise Exception(f"CAPTCHA solving failed: {result_response.text}")
            
            raise Exception("CAPTCHA solving timeout")
            
        except Exception as e:
            print(f"CAPTCHA solving error: {e}")
            return None
    
    def solve_image_captcha(self, driver, image_element):
        """Solve image-based CAPTCHA"""
        try:
            # Take screenshot of CAPTCHA image
            image_data = image_element.screenshot_as_base64
            
            # Submit to 2captcha
            submit_url = f"{self.base_url}/in.php"
            submit_data = {
                'key': self.api_key,
                'method': 'base64',
                'body': image_data
            }
            
            response = requests.post(submit_url, data=submit_data)
            if not response.text.startswith('OK|'):
                return None
            
            captcha_id = response.text.split('|')[1]
            
            # Wait for solution
            result_url = f"{self.base_url}/res.php"
            for _ in range(20):
                time.sleep(5)
                result_response = requests.get(result_url, params={
                    'key': self.api_key,
                    'action': 'get',
                    'id': captcha_id
                })
                
                if result_response.text.startswith('OK|'):
                    return result_response.text.split('|')[1]
            
            return None
            
        except Exception as e:
            print(f"Image CAPTCHA solving error: {e}")
            return None
    
    def handle_google_captcha(self, driver):
        """Handle Google's 'I'm not a robot' CAPTCHA"""
        try:
            # Look for reCAPTCHA iframe
            WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "iframe[src*='recaptcha']"))
            )
            
            # Switch to reCAPTCHA iframe
            recaptcha_iframe = driver.find_element(By.CSS_SELECTOR, "iframe[src*='recaptcha']")
            driver.switch_to.frame(recaptcha_iframe)
            
            # Find and click the checkbox
            checkbox = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, "recaptcha-anchor"))
            )
            checkbox.click()
            
            # Switch back to main content
            driver.switch_to.default_content()
            
            # Wait for potential challenge
            time.sleep(3)
            
            # Check if challenge appeared
            try:
                challenge_iframe = driver.find_element(By.CSS_SELECTOR, "iframe[src*='bframe']")
                if challenge_iframe:
                    print("⚠️ reCAPTCHA challenge detected - requires advanced solving")
                    # Here you would implement image/audio challenge solving
                    return False
            except:
                pass
            
            return True
            
        except Exception as e:
            print(f"Google CAPTCHA handling error: {e}")
            return False
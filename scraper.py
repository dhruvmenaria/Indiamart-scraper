import time
import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

class IndiamartScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def _create_driver(self):
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        return driver

    def get_categories(self):
        driver = self._create_driver()
        try:
            driver.get('https://dir.indiamart.com/')
            time.sleep(3)
            with open('output/debug.html', 'w', encoding='utf-8') as f:
                f.write(driver.page_source)
            print(f"Page title: {driver.title}")
            links = driver.find_elements(By.TAG_NAME, 'a')
            print(f"Total links found: {len(links)}")
            categories = []
            for link in links:
                href = link.get_attribute('href')
                text = link.text.strip()
                if href and 'dir.indiamart.com/' in href and text and len(text) > 2 and '.html' in href:
                    categories.append({'name': text, 'url': href})
            seen = set()
            unique = []
            for cat in categories:
                if cat['url'] not in seen:
                    seen.add(cat['url'])
                    unique.append(cat)
            return unique
        except Exception as e:
            print(f"Error: {e}")
            return []
        finally:
            driver.quit()

    def get_suppliers(self, category_url):
        driver = self._create_driver()
        try:
            driver.get(category_url)
            time.sleep(3)
            
            with open('output/debug_suppliers.html', 'w', encoding='utf-8') as f:
                f.write(driver.page_source)
            
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            
            suppliers = []
            cards = soup.find_all(class_='pla-product-card')
            print(f"Found {len(cards)} supplier cards")
            
            for card in cards:
                try:
                    name_el = card.find(class_='pla-company-name')
                    product_el = card.find(class_='pla-product-name')
                    price_el = card.find(class_='pla-product-price')
                    link_el = card.find('a', href=True)
                    
                    supplier = {
                        'company': name_el.get_text(strip=True) if name_el else '',
                        'product': product_el.get_text(strip=True) if product_el else '',
                        'price': price_el.get_text(strip=True) if price_el else '',
                        'url': link_el['href'] if link_el else '',
                    }
                    if supplier['company']:
                        suppliers.append(supplier)
                except Exception as e:
                    continue
            
            return suppliers
        except Exception as e:
            print(f"Error: {e}")
            return []
        finally:
            driver.quit()

    def get_supplier_details(self, supplier_url):
        pass

from bs4 import BeautifulSoup
import re

class PageClassifier:
    def __init__(self):
        pass

    def classify(self, html_content, url, title, status_code):
        if not html_content:
            return "Unreachable"
        
        soup = BeautifulSoup(html_content, 'html.parser')
        text_content = soup.get_text().lower()
        title_lower = title.lower() if title else ""
        url_lower = url.lower()

        # 1. Error Pages
        if status_code >= 400:
            return "Error Page"
        if "404" in title_lower or "not found" in title_lower:
            return "Error Page"

        # 2. Login Pages
        # Check for password fields
        password_inputs = soup.find_all('input', {'type': 'password'})
        if password_inputs:
            return "Login Page"
        
        login_keywords = ["sign in", "log in", "login", "username", "password"]
        if any(keyword in title_lower for keyword in login_keywords):
            return "Login Page"

        # 3. Admin Panels
        admin_keywords = ["admin", "administrator", "administration", "control panel"]
        if any(keyword in title_lower for keyword in admin_keywords):
            return "Admin Panel"
        if "/admin" in url_lower:
            return "Admin Panel"

        # 4. Dashboards
        if "dashboard" in title_lower or "dashboard" in url_lower:
            return "Dashboard"

        # 5. Default Landing Pages
        default_keywords = ["welcome to nginx", "apache2 ubuntu default page", "iis windows server", "it works!"]
        if any(keyword in text_content for keyword in default_keywords):
            return "Default Landing Page"

        # 6. Content/General
        return "General/Unknown"

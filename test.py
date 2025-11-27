from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

# Launch Chrome
driver = webdriver.Chrome()

# Open Python.org
driver.get("https://www.python.org")

# Check page title
assert "Python" in driver.title

# Locate the search bar
elem = driver.find_element(By.NAME, "q")

# Clear and type into it
elem.clear()
elem.send_keys("pycon")
elem.send_keys(Keys.RETURN)

# Check that results page is not empty
assert "No results found." not in driver.page_source

# Close browser
driver.close()

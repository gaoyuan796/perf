from time import sleep
from random import randint
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument('--no-sandbox')
driver = webdriver.Chrome(chrome_options=chrome_options)
driver.set_window_size(1080,1000)
protocol = "https://"
serverUrl = "roche.demoapp.navifyperf.rginger.com:"
port = "443"
username = "rocheprimaryuser@yahoo.com"
password = "Rm91bmRhdGlvbjEhMkAzIw=="
thinkTime = 30
waitTime = 30

wait = WebDriverWait(driver, waitTime)
def main():
    driver.get(protocol + serverUrl + port)
    element = wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@data-e2e-label="Login"]')))
    sleep(randint(0, thinkTime))
    loginButton = driver.find_element_by_xpath('//button[@data-e2e-label="Login"]')
    loginButton.click()
    element = wait.until(EC.element_to_be_clickable((By.XPATH,'//input[@data-e2e-label="identification_username"]')))
    sleep(randint(0, thinkTime))
    emailInput = driver.find_element_by_xpath('//input[@data-e2e-label="identification_username"]')
    emailInput.click()
    emailInput.clear()
    emailInput.send_keys(username)
    element = wait.until(EC.element_to_be_clickable((By.XPATH,'//[@data-e2e-label="identification_submit"]')))
    signInButton = driver.find_element_by_xpath('//[@data-e2e-label="identification_submit"]')
    signInButton.click()
    element = wait.until(EC.element_to_be_clickable((By.XPATH,'//input[@data-e2e-label="credentials_password"]')))
    passwordInput = driver.find_element_by_xpath('//input[@data-e2e-label="credentials_password"]')
    passwordInput.click()
    passwordInput.clear()
    passwordInput.send_keys(password)
    element = wait.until(EC.element_to_be_clickable((By.XPATH,'//[@data-e2e-label="credentials_submit"]')))
    signInButton = driver.find_element_by_xpath('//[@data-e2e-label="credentials_submit"]')
    signInButton.click()
    element = wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@data-e2e-label="patientListButton"]')))
    sleep(randint(0, thinkTime))
    patientListButton = driver.find_element_by_xpath('//button[@data-e2e-label="patientListButton"]')
    patientListButton.click()
    wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@data-e2e-label="addPatientButton"]')))
    for i in range(10):
        driver.refresh()
        wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@data-e2e-label="addPatientButton"]')))

    sleep(randint(0, thinkTime))
    addPatientButton = driver.find_element_by_xpath('//button[@data-e2e-label="addPatientButton"]')
    addPatientButton.click()
    wait.until(EC.presence_of_element_located((By.XPATH,'//h2[@data-e2e-label="addEditPatient"]')))
    for i in range(10):
        driver.refresh()
        wait.until(EC.presence_of_element_located((By.XPATH,'//h2[@data-e2e-label="addEditPatient"]')))

    sleep(randint(0, thinkTime))
    wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@data-e2e-label="Logout"]')))
    logoutButton = driver.find_element_by_xpath('//button[@data-e2e-label="Logout"]')
    logoutButton.click()
    element = wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@data-e2e-label="Login"]')))

main()

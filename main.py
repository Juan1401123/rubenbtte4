# %%
import re
import time
from colorama import Fore
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
import pandas as pd
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException
import random
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.common.exceptions import NoSuchElementException
import math
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import UnexpectedAlertPresentException
from selenium.common.exceptions import ElementNotInteractableException

# %%
options = Options()
urlcats=['https://www.newark.com/c/sensors-transducers/sensors/optical-sensors/photoelectric-sensors?searchref=searchlookahead']#aqui pones el enlace de categoria a extraer

options.add_argument('--disable-application-cache')
options.add_argument('--disable-blink-features=AutomationControlled')
options.add_argument("--disable-cookies")
options.add_argument("--disable-extensions")
options.add_argument('--no-sandbox')
options.add_argument("--disable-extensions")
options.add_argument("start-maximized")
options.add_argument('--disable-gpu')
# options.add_argument("--headless")  
# options.add_argument("--disable-gpu")
options.add_argument("--disable-dev-shm-usage")
options.add_argument('--ignore-urlfetcher-cert-requests')
options.add_argument('--no-first-run')
options.add_argument("--disable-popup-blocking") 
driver = webdriver.Chrome(options=options)


# %%
Mfr_Part=[]
Quantity_Available=[]
Order_Code=[]
Price=[]
Product_Status=[]
Sensing_Method=[]
Sensing_Distance=[]
Response_Time=[]
Manufacturer_Description=[]
Availability=[]
price_for=[]
sensor_type=[]
Sensing_Range_Max=[]
Sensor_Mounting=[]
Sensing_Distance=[]
Sensor_Output_Type=[]
Gap_Width=[]
Colour_Processing_Mode=[]
Aperture_Width=[]


# %%


# %%

# %%
for e in urlcats:
    driver.get(e)
    descnum=1
    WebDriverWait(driver, 15).until(
    EC.visibility_of_element_located((By.TAG_NAME, "h1")))
    while descnum==1:
        WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.TAG_NAME, "tbody")))
        url_actual = driver.current_url
        inicio = time.time()
        driver.execute_script("window.scrollBy(0, 5700);")
        page=BeautifulSoup(driver.page_source, 'html.parser')
        table=page.find('tbody',class_=re.compile('ProductListerTablestyles'))    
        allrows=table.find_all('tr',class_=re.compile('ProductListerTablestyles__TableRow'))
        for row in allrows:
            try:
                preMfr_part=row.find('td',class_=re.compile('MANUFACTURER_PART_NO')).text.strip()
            except AttributeError:
                preMfr_part=None
            try:
                preQuantity_Available=','.join(row.find('div',class_=re.compile('QuantityAddToBasketTable')).text.strip().split(':')[-2:])
            except AttributeError:
                preQuantity_Available=None
            try:
                prePrice=row.find('div',class_=re.compile('PriceBreakupTableCellstyles__Price')).text.strip()
            except AttributeError:
                prePrice=None
            try:
                prePrice_for=row.find('td',class_=re.compile('consolidatedPriceFor')).text.strip()
            except AttributeError:
                prePrice_for=None
                        
            try:
                preProduct_Status=row.find('div',class_=re.compile('InStockStatusstyles')).text.strip()
            except AttributeError:
                preProduct_Status=None
            try:
                preManufacturer_Description=row.find_all('td',class_=re.compile('MANUFACTURER'))[1].text.strip()
            except AttributeError:
                preManufacturer_Description=None
            try:
                preAvailability=row.find('div',class_=re.compile('Availability')).text.strip()
            except AttributeError:
                preAvailability=None
            try:
                preSensing_Method=row.find_all('td',class_=re.compile('extended-attribute'))[6].text.strip()
            except AttributeError:
                preSensing_Method=None
            try:
                preSensing_Distance=row.find_all('td',class_=re.compile('extended-attribute'))[4].text.strip()
            except AttributeError:
                preSensing_Distance=None
            try:
                preResponse_Time=row.find_all('td',class_=re.compile('extended-attribute'))[2].text.strip()
            except AttributeError:
                preResponse_Time=None
            try:
                preOrder_Code=row.find('td',class_=re.compile('PRODUCT_PUBLIC_ID')).text.strip()
            except AttributeError:
                preOrder_Code=None
            try:
                presensor_type=row.find_all('td',class_=re.compile('extended-attribute'))[0].text.strip()
            except AttributeError:
                presensor_type=None
            try:
                preSensing_Range_Max=row.find_all('td',class_=re.compile('extended-attribute'))[1].text.strip() 
            except AttributeError:
                preSensing_Range_Max=None
            try:
                preSensor_Mounting=row.find_all('td',class_=re.compile('extended-attribute'))[3].text.strip()
            except AttributeError:
                preSensor_Mounting=None
            try:
                preSensor_Output_Type=row.find_all('td',class_=re.compile('extended-attribute'))[5].text.strip()
            except AttributeError:
                preSensor_Output_Type=None
            try:
                preGap_Width=row.find_all('td',class_=re.compile('extended-attribute'))[7].text.strip()
            except AttributeError:
                preGap_Width=None
            try:
                preColour_Processing_Mode=row.find_all('td',class_=re.compile('extended-attribute'))[8].text.strip()
            except AttributeError:
                preColour_Processing_Mode=None
            try:
                preAperture_Width=row.find_all('td',class_=re.compile('extended-attribute'))[9].text.strip()
            except AttributeError:
                preAperture_Width=None
            Mfr_Part.append(preMfr_part)
            Quantity_Available.append(preQuantity_Available)
            Price.append(prePrice)
            Product_Status.append(preProduct_Status)
            Manufacturer_Description.append(preManufacturer_Description)
            Availability.append(preAvailability)
            Sensing_Method.append(preSensing_Method)
            Sensing_Distance.append(preSensing_Distance)
            Response_Time.append(preResponse_Time)
            Order_Code.append(preOrder_Code)
            sensor_type.append(presensor_type)
            Sensing_Range_Max.append(preSensing_Range_Max)
            Sensor_Mounting.append(preSensor_Mounting)
            Sensor_Output_Type.append(preSensor_Output_Type)
            Gap_Width.append(preGap_Width)
            Colour_Processing_Mode.append(preColour_Processing_Mode)
            Aperture_Width.append(preAperture_Width)
            
        if len(driver.find_elements(By.XPATH, "//button[.//*[contains(@aria-label,'Next Page')]]"))>0:
            try:
                driver.find_element(By.XPATH, "//button[.//*[contains(@aria-label,'Next Page')]]").click()
                time.sleep(2)
            except (ElementClickInterceptedException, StaleElementReferenceException, NoSuchElementException, ElementNotInteractableException) as e:
              descnum=0
        else:
            descnum=0
        try:
            WebDriverWait(driver, 20).until(
            lambda d: d.current_url != url_actual)
        except:
           descnum = 0
            



# %%
sample=pd.DataFrame({'Mfr_Part':Mfr_Part,'Quantity_Available':Quantity_Available,'Price':Price,'Product_Status':Product_Status,'Manufacturer_Description':Manufacturer_Description,'Availability':Availability,'Sensing_Method':Sensing_Method,'Sensing_Distance':Sensing_Distance,'Response_Time':Response_Time,'Order_Code':Order_Code,'sensor_type':sensor_type,'Sensing_Range_Max':Sensing_Range_Max,'Sensor_Mounting':Sensor_Mounting,'Sensor_Output_Type':Sensor_Output_Type,'Gap_Width':Gap_Width,'Colour_Processing_Mode':Colour_Processing_Mode,'Aperture_Width':Aperture_Width})

# %%
sample.to_excel('newarkPhotoelectricSensors1.xlsx', index=False)#nombre del documento



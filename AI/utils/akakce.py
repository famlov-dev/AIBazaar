from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
driver = webdriver.Chrome(options=options)

driver.get("https://www.akakce.com/vitamin-mineral/en-ucuz-ligone-melatonin-3-mg-90-cigneme-tableti-fiyati,166840700.html")

wait = WebDriverWait(driver, 15)

canvas = wait.until(EC.presence_of_element_located((By.ID, "PG_C")))
tooltip = wait.until(EC.presence_of_element_located((By.ID, "tooltip")))


canvas_width = canvas.size['width']//2
canvas_height = canvas.size['height']//2
canvas_center_y = canvas_height // 2

start_x = 54
end_x = canvas_width
step = 10  # daha sık tarama yapılabilir

prices = []
driver.execute_script(
    "arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", canvas
)
time.sleep(1)
element = driver.find_element(By.XPATH, "//label[@data-len='365']")
driver.execute_script("arguments[0].click();", element)
for x in range(start_x, end_x, step):
    try:
        ActionChains(driver).move_to_element_with_offset(canvas, x, canvas_center_y).perform()
        time.sleep(1)

        if tooltip.text:
            prices.append((x, tooltip.text))
            print(f"x={x}px → {tooltip.text}")
        else:
            prices.append((x, "Boş/Tooltip çıkmadı"))
            print(f"x={x}px → ⚠️ Boş tooltip")
    except Exception as e:
        print(f"x={x}px → ❌ Hata: {e}")


driver.quit()
print("\n🎯 Toplanan Veriler:")
for x, p in prices:
    print(f"{x}px → {p}")

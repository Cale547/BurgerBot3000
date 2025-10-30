import time
import requests
import os
import urllib.request
import re


year = '2025'
week = '6'

#response = requests.get("https://www.mangold.nu/mangold-trade-center")
#links = re.findall('https:\/\/www.canva.com\/design[a-zA-Z\/\d]*view', response.text)
#print(links)

#with open("BurgerBot3000/såscode.html", 'wb') as f:
#    f.write(response.content)




#canva_url = links[0]
canva_url = "https://www.canva.com/design/DAFjtmoRI78/view"
canva_response = requests.get(canva_url)
rätter = re.findall('Måndag.*`/`n"}]', canva_response.text)
print(rätter)

with open("BurgerBot3000/rätter.txt", 'w') as f:
    f.write(rätter[0])







#_mXnjA
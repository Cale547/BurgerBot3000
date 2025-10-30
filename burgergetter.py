import time
import requests
import os

#year = input("Vilket år är det? ")
#week = input("Vilken vecka är det? ")
year = '2025'
week = '6'

url = "https://www.mangold.nu/s/Veckomeny-" + year + "-" + week + ".pdf"
print("Url:",url)

headers = {
        "User-Agent": "Kalle Anderssons burgar-bot",
    }
response = requests.get(url, headers=headers, timeout=20)
#print(type(response))
#response.text

newpath = 'C:/Users/cubem/Documents/Programming/BurgerBot3000/' + year
filepath = newpath + '/' + week + '.pdf'
print("Newpath:",newpath)
if not os.path.exists(newpath):
    print("Created folder for new year")
    os.makedirs(newpath)

#print("Path:",path)
if os.path.isfile(filepath):
    print("File exists!")
    with open(filepath, 'wb') as f:
        f.write(response.content)

else:
    with open(filepath, 'xb') as f:
        f.write(response.content)

"https://www.mangold.nu/s/Veckomeny-2025-6.pdf"
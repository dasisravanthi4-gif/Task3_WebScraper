import requests
import re
from datetime import datetime
url = 'https://www.ndtv.com/latest'
response = requests.get(url)
html = response.text
headlines = re.findall(r'<h[1-3][^>]>(.?)</h[1-3]>', html)

date_today = datetime.now().strftime('%Y-%m-%d')
filename = f'headlines_{date_today}.txt'


with open(filename, 'w', encoding='utf-8') as file:
    for headline in headlines:
        clean_text = re.sub(r'<.*?>', '', headline)  
        if clean_text.strip():
            print(clean_text.strip())
            file.write(clean_text.strip() + '\n')

print(f" Headlines saved to '{filename}'")
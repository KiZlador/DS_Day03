#!/usr/bin/env python3

#python -m cProfile -s tottime financial.py 'MSFT' 'Total Revenue' > profiling-sleep.txt
#с time.sleep(5)

#python -m cProfile -s tottime financial.py 'MSFT' 'Total Revenue' > profiling-tottime.txt


import sys 
import requests
import time
from bs4 import BeautifulSoup
import re

def get_data(tckr, fld):

    #time.sleep(5)

    url = f"https://finance.yahoo.com/quote/{tckr}/financials"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    page = requests.get(url, headers=headers)
    
    if page.status_code != 200:
        raise Exception("URL does not opened")

    soup = BeautifulSoup(page.text, "html.parser")

    pattern_row = re.compile(r'row.*')
    pattern_col = re.compile(r'column yf-t22klz.*')
    pattern_table = re.compile(r'tableBody.*')

    table = soup.find_all('div', class_=pattern_table)
    for t in table:
        rows =t.find_all('div', class_=pattern_row)
        for row in rows:
            if fld in row.text:
                values = row.find_all('div', class_=pattern_col)
                ans = [fld]
                for v in values:
                    ans.append(v.text)
                return tuple(ans)
    
    raise Exception(f'{fld} not found')




if __name__ == '__main__':
    try:
        if (len(sys.argv)) != 3:
            raise Exception("Only 2 arguments required")
        
        tckr = sys.argv[1]
        field = sys.argv[2]

        print(get_data(tckr, field))

    except Exception as e:
        print(f"Error {e}")
        sys.exit(1)
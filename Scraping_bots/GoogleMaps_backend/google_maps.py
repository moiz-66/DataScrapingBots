import os,re,csv
from curses.ascii import isdigit

import pandas as pd
import time,random
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright


def get_html(url):
    my_user_agent  = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    with sync_playwright() as p:
        cookies_file = "../../Google_scraper/cookies.json"
        browser = p.chromium.launch(headless=False)
        if os.path.exists(cookies_file):
            context = browser.new_context(storage_state = cookies_file,
                                          user_agent = my_user_agent,
                                          locale = "fr-FR")
        else:
            context = browser.new_context(user_agent = my_user_agent,
                                          locale = "fr-FR")

        page = context.new_page()
        try:
            page.goto(url,timeout=60000,wait_until="domcontentloaded")
        except Exception as  e:
            f"skiped the site something went wrong {e} "
            browser.close()
            return None

        input('press enter')
        time.sleep(random.uniform(1,3))
        html = page.content()
        if not os.path.exists(cookies_file):
            context.storage_state(path = cookies_file)
        browser.close()
        return html

def extract_website(url):
    my_user_agent  = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    with sync_playwright() as p:
        cookies_file = "../../Google_scraper/cookies.json"
        browser = p.chromium.launch(headless=True)
        if os.path.exists(cookies_file):
            context = browser.new_context(storage_state = cookies_file,
                                          user_agent = my_user_agent,
                                          locale = "fr-FR")
        else:
            context = browser.new_context(user_agent = my_user_agent,
                                          locale = "fr-FR")

        page = context.new_page()
        try:
            page.goto(url, wait_until="load", timeout=20000)
            return page.content()
        except Exception as  e:
            f"skiped the site something went wrong {e} "
            browser.close()
            return None

def get_maps_links(html):
    gprof_links = []
    if html:
        soup = BeautifulSoup(html,"html.parser")
        parse_links = soup.find_all('a',class_='hfpxzc')
        for link in parse_links:
            prof_link = link['href']
            gprof_links.append(prof_link)
        print(gprof_links)
        print(len(gprof_links))

    return gprof_links

def get_maps_info(links):


    phone_pattern = r"\+\d[\d\s\-\(\)]+"
    url_pattern = r"(https?://[^\s\"']+\.com|[a-zA-Z0-9.-]+\.com)"
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    for link in links:
        all_data = []
        html = extract_website(link)
        if not html:
            print("no html found! ")
            continue
        soup = BeautifulSoup(html,'html.parser')
        #name
        name = soup.find('h1',class_='DUwDvf lfPIob').get_text()
        print(name)

        # email
        web = soup.find_all("div",class_="rogA2c ITvuef")
        email = 'email not found!'
        for div in web:
            found = re.findall(email_pattern,div.get_text(strip=True))
            if found:
                email = found[0]


        # phone number
        num_info = soup.find_all('div',class_='m6QErb XiKgde')
        number = 'not found'
        for div in num_info:
            match = re.findall(phone_pattern,div.get_text(strip=True))
            if match:
                number = match[0] if  match else 'no phone number found'
                break

        # website
        soup = soup.find('div',class_='m6QErb XiKgde')
        website = 'not found'
        for div in soup:
            get_website = re.findall(url_pattern,div.get_text(strip=True))
            if get_website:
                for _ in get_website:
                    if '.com' in _:
                        web_get = _
                        if web_get:
                            if web_get == 'not found':
                                website = 'not found!'
                            else:
                                if 'com' in web_get:
                                    website = 'http://' + web_get
                                else:
                                    website = web_get

                        else:
                            website = 'not found!'
                    else:
                        website = 'not found!'

                if website != 'not found':
                    if website is not None:
                        html = extract_website(website)
                        if html:
                            soup = BeautifulSoup(html,'html.parser')
                            text = soup.get_text(strip=True)
                            find = re.findall(email_pattern,text)
                            if find:
                                email_1 = find[0]
                                email_2 = ''.join(ch for ch in email_1 if not ch.isdigit())
                                email = re.sub(r'\.com*.','.com',email_2)
                            else:
                                email = 'email no present in webite!'
                        else:
                            email = 'not found!'
                            continue
                    else:
                        website = 'not found!'

                else:
                    email = 'email not found!'
                    continue

                print(email)
                print(name)
                print(number)
                print(link)

        p_data = {'name':name,
                  'phone_num':number,
                  "email": ''.join(ch for ch in email if not ch.isdigit()),
                  'website':website,
                  'maps_link':link,
                  }

        all_data.append(p_data)

        with open(file_path, 'a', newline='', encoding='utf-8') as file:
            header = all_data[0].keys()
            writer = csv.DictWriter(file, fieldnames=header)
            if os.path.getsize(file_path) == 0:
                writer.writeheader()
            writer.writerows(all_data)
            print('file is saved successfully!')


def main():
    global file_path
    path = input('enter the file path')
    file_path = path + '.csv'

    url = input('enter the url ')
    html = get_html(url)
    links = get_maps_links(html)
    get_maps_info(links)


    df = pd.read_csv(file_path)
    excel_file = file_path.replace('.csv','.xlsx')
    df.to_excel(excel_file,index=False)
    print(f'file saves successful in the location {excel_file}')


if __name__ == "__main__":
    main()

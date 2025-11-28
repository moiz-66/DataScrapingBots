from playwright.sync_api import sync_playwright
import os,time,csv,re
import pandas as pd
from bs4 import BeautifulSoup

class Yelp:
    file_path = 'yelp_embroidery_huston.csv'
    user_agent = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'
    # Extract yelp html
    @staticmethod
    def get_yelp(url):
        cookies_file = 'cookies.json'
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False,args=['--disable-blink-features=AutomationControlled'])
            with open('/Users/mc/PycharmProjects/python_project/zillow/stealth.js','r') as f:
                stealth_script = f.read()
            if os.path.exists(cookies_file):
                context = browser.new_context(user_agent=Yelp.user_agent,storage_state=cookies_file,locale = 'fr-FR',java_script_enabled=True)
            else:
                context = browser.new_context(user_agent=Yelp.user_agent,locale='fr-Fr')
            context.add_init_script(stealth_script)
            page = context.new_page()
            page.goto(url,wait_until="domcontentloaded",timeout=100000)
            page.wait_for_selector('div')
            time.sleep(1)
            html = page.content()
            if not os.path.exists(cookies_file):
                context.storage_state(path=cookies_file)
        return html
    # Extract sub_link html
    @staticmethod
    def get_yelp_one(url):
        cookies_file = 'cookies2.json'
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False,args=['--disable-blink-features=AutomationControlled'])
            with open('/Users/mc/PycharmProjects/python_project/zillow/stealth.js','r') as f:
                stealth_script = f.read()
            if os.path.exists(cookies_file):
                context = browser.new_context(user_agent=Yelp.user_agent,storage_state=cookies_file,locale = 'fr-FR',java_script_enabled=True)
            else:
                context = browser.new_context(user_agent=Yelp.user_agent,locale='fr-Fr')
            context.add_init_script(stealth_script)
            page = context.new_page()
            try:
                page.goto(url,wait_until="domcontentloaded",timeout=100000)
            except Exception:
                print(f'❌')
            page.wait_for_selector('div')
            time.sleep(1)
            html = page.content()
            if not os.path.exists(cookies_file):
                context.storage_state(path=cookies_file)
        return html
    # Extract website html
    @staticmethod
    def get_yelp_two(url):
        cookies_file = 'cookies2.json'
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True,args=['--disable-blink-features=AutomationControlled'])
            with open('/Users/mc/PycharmProjects/python_project/zillow/stealth.js', 'r') as f:
                stealth_script = f.read()
            if os.path.exists(cookies_file):
                context = browser.new_context(user_agent=Yelp.user_agent, storage_state=cookies_file, locale='fr-FR',
                                              java_script_enabled=True)
            else:
                context = browser.new_context(user_agent=Yelp.user_agent, locale='fr-Fr')
            context.add_init_script(stealth_script)
            page = context.new_page()
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=100000)
            except Exception as e:
                print(f'❌')
            page.wait_for_selector('body')
            time.sleep(2)
            html = page.content()
            if not os.path.exists(cookies_file):
                context.storage_state(path=cookies_file)
        return html
    # Extract list links
    @staticmethod
    def get_comp_link(html):
        links = []
        soup = BeautifulSoup(html,'html.parser')
        cl = soup.find_all('h3',class_='y-css-hcgwj4')
        url_='https://www.yelp.com'
        for link  in cl:
            a =  link.find('a')
            if a:
                full_link = url_ +  a['href']
                links.append(full_link)
        print(f'{len(links)} links are extracted.......................... ')
        print()
        return links
    # Extract values
    @staticmethod
    def get_values(comp_links):
        for link in comp_links:
            if link:
                try:
                    # Extracting link html
                    time.sleep(1)
                    comp_link_html = Yelp.get_yelp_one(link)
                    soup = BeautifulSoup(comp_link_html,'html.parser')
                    #title
                    title = soup.find("title").get_text()
                    title_name = title.split('-')[0]
                    div = soup.find('div',class_='y-css-y8tdj8')
                    # real name
                    real_n = soup.find('div',class_='headingLight__09f24__N86u1 y-css-74ugvt')
                    if real_n:
                        name = real_n.get_text()
                    else:
                        name = title_name
                    #website
                    website_1 = div.find('p', {'data-font-weight': 'semibold'})
                    if website_1:
                        web_1 = website_1.get_text()
                        website = web_1.split('/')[0]
                    else:
                        website = 'None'
                    # owner name
                    owner =  soup.find('section',{'aria-label':'About the Business'})
                    owner_name = owner.find('p',{"data-font-weight":"bold"})
                    if owner_name:
                        owner_is = owner_name.get_text() if owner_name else None
                    else:
                        owner_is = 'None'
                    #number
                    num = div.find_all('p',{'data-font-weight':'semibold'})
                    if num:
                        number = num[1].get_text()


                    else:
                        number = 'None'
                    #email
                    full_link = 'https://www.' + website
                    email = Yelp.get_email(full_link)
                    if not email:
                        full_email = 'none'
                    else:
                        full = email[0]
                        full_e =''.join(ch for ch in full if not ch.isdigit())
                        full_email = re.sub(r'\.com.*','.com',full_e)


                    parameters = {'name':name,'number':number ,'email':full_email,"owner_name":owner_is}
                    print(parameters)
                    Yelp.data_to_csv(parameters)
                except Exception:
                    print(f'❌')
                    continue
    # Convert file to excel
    @staticmethod
    def to_excel():
        df = pd.read_csv(Yelp.file_path)
        df.to_excel('zillow_data_file.xlxs')
        print(f'file converted to excel formate in the location {Yelp.file_path}')
    # Extract email from website
    @staticmethod
    def get_email(html):
        link_html = Yelp.get_yelp_two(html)
        soup = BeautifulSoup(link_html, 'html.parser')
        text = soup.get_text()
        email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        email = re.findall(email_pattern, text)
        return email
    # Convert to csv
    @staticmethod
    def data_to_csv(parameter):
        data = [parameter]

        file_exists = os.path.exists(Yelp.file_path)
        with open(Yelp.file_path,'a' if file_exists else 'w',newline='',encoding='utf-8') as f:
            writer = csv.DictWriter(f,fieldnames=data[0].keys())
            if not file_exists:
                writer.writeheader()
            writer.writerows(data)
        print('file saved successfully!')

    @staticmethod
    def main():
        print('processing        please wait ..................')
        print()
        num = 1
        # Number Pagination 
        for i in range(10,240,10):
            url = f'https://www.yelp.com/search?find_desc=Screen+Printing+and+Embroidery&find_loc=Philadelphia%2C+PA&start={i}'
            print(url)
            html = Yelp.get_yelp(url)
            comp_links = Yelp.get_comp_link(html)
            Yelp.get_values(comp_links)
            num+=1
        df = pd.read_csv('yelp_embroidery_chicago.csv')
        df.to_excel('chicago-data.xlsx')
        print('data saved successfully!')
        print(f'page number --------------------------   {num}------------------------')

if __name__ == '__main__':
    Yelp.main()
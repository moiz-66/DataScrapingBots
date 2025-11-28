import os,csv,time,uuid,random,urllib.parse
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import urllib.parse
import json

def make_proxy():
    sess_id = uuid.uuid4().hex[:8]
    return {
        "server": "https://aus.360s5.com:3680",
        "username": f"68029304-zone-custom-sessid-{sess_id}-sessTime-1",
        "password": "GuPdaFrL"
    }

def detect_captcha(page):
    html = page.content().lower()
    return (
            "captcha" in html or
            "verify you are human" in html or
            "checking your browser" in html or
            "Effectuez" in html
    )

def extract_data(url):
    file_path = '../../zillow/file.html'
    storage_file = "../../zillow/storage_file2.json"
    user_agents = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    # proxy = make_proxy()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        with open("../../zillow/stealth.js", "r") as f:
            stealth_script = f.read()

        if os.path.exists(storage_file):
            time.sleep(1)
            context = browser.new_context(storage_state=storage_file,user_agent=user_agents, locale='fr-FR',java_script_enabled=True)
        else:
            context = browser.new_context(user_agent=user_agents,locale='fr-FR')

        context.add_init_script(stealth_script)
        page = context.new_page()
        page.goto(url, timeout=0,wait_until="domcontentloaded")
        time.sleep(random.uniform(1.0, 3.0))
        input("press enter")
        page.wait_for_load_state()
        results_box = 'div'
        page.wait_for_selector(results_box, timeout=0)
        html = page.content()
        if not os.path.exists(storage_file):
            context.storage_state(path=storage_file)
        with open(file_path,'w',encoding = "utf-8") as file:
            file.write(html)
        context.close()
        browser.close()
        return html

def extract_data_1(url):
    file_path = '../../zillow/file.html'
    storage_file = "../../zillow/storage_file.json"
    user_agents = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    # proxy = make_proxy()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        with open("../../zillow/stealth.js", "r") as f:
            stealth_script = f.read()
        if os.path.exists(storage_file):
            context = browser.new_context(storage_state=storage_file,
                                          user_agent=user_agents,
                                          locale='fr-FR',java_script_enabled=True)
        else:
            context = browser.new_context(user_agent=user_agents,
                                          locale='fr-FR')
        context.add_init_script(stealth_script)
        page = context.new_page()
        try :
            page.goto(url, timeout=0,wait_until="domcontentloaded")
        except Exception as e:
            print(f'failed to load url {e}')
            return None
        time.sleep(0.5)
        html = page.content()
        if not os.path.exists(storage_file):
            context.storage_state(path=storage_file)
        with open(file_path,'w',encoding = "utf-8") as file:
            file.write(html)
        context.close()
        return html

def extract_product_links(p_html):
    all_links = []
    soup = BeautifulSoup(p_html, 'html.parser')
    div = soup.find_all('div',{'data-testid':'property-card-data'})
    for link in div:
        link_ = link.find('a')['href']
        all_links.append(link_)
    print(len(all_links))
    return  all_links

def extract_info(all_links):
    file_path = '../../zillow/zillow_Full_Data_8.csv'
    count = 1
    for link in all_links:

        if link:
            link_html = extract_data_1(link)
            if link_html:
                soup =  BeautifulSoup(link_html,'html.parser')
                #first type link
                final_soup = soup.find('div',class_='styles__StyledPriorityModules-fshdp-8-112-0__sc-12449wv-1 eaYYAj')
                if final_soup:
                    data_s = final_soup
                elif soup:
                    data_s = soup
                else:
                    data_s = soup.find('div',{'data-testid':'property-overview'})
                section_data = data_s

                if section_data:
                    parse = section_data
                else:
                    parse = None

                try:
                    address = soup.find('title').get_text(strip=True)
                    split = address.split(",")
                except Exception as e:
                    print(e)
                    continue


                if parse:
                    try:
                        street = split[0].strip()
                        state = 'TX'
                        hyper_link = link
                        city = split[1].strip() if address else 'none'
                        zip_code = split[-1].strip()
                    except IndexError:
                        print('index error')
                        continue

                    # price
                    sale_price = parse.find('span',{'data-testid':'price'})
                    sale_price2 = soup.find('div',class_='styles__StyledPriceAndBathWrapper-fshdp-8-112-0__sc-ncazb7-1 jkPupH')
                    if sale_price:
                        price = sale_price.get_text() if sale_price2 else 'price is none'

                    elif sale_price2:
                        price = sale_price2.find('span',class_='Text-c11n-8-100-2__sc-aiai24-0 sc-cBIjbw fUmlxJ juyHeb').get_text() if sale_price2 else 'price is none'


                    else:
                        div = parse.find('div',{'data-testid':'home-info'})
                        span = div.find('span',class_='Text-c11n-8-109-3__sc-aiai24-0 sc-iUVJNI cEHZrB efTlCp price-text')
                        price = span.get_text() if span else 'price is none'
                    full_price = price



                    # bedrooms
                    bed_rooms = parse.find('span',class_='Text-c11n-8-112-0__sc-aiai24-0 styles__StyledValueText-fshdp-8-112-0__sc-12ivusx-1 fXfDch ilBzMz --medium')
                    bed_rooms_2 = parse.find('span',class_='Text-c11n-8-112-0__sc-aiai24-0 styles__StyledValueText-fshdp-8-112-0__sc-12ivusx-1 fXfDch ilBzMz --medium')
                    div = soup.find('div', {'data-testid': 'bed-bath-sqft-fact-container'})
                    get_bed = soup.find('div', {'data-testid': 'bed-bath-sqft-text__container'})

                    if bed_rooms:
                        bed = bed_rooms.get_text()
                    elif bed_rooms_2:
                        bed = bed_rooms.get_text()

                    elif div:
                            bed = div.find('span',class_='Text-c11n-8-100-2__sc-aiai24-0 styles__StyledValueText-fshdp-8-112-0__sc-12ivusx-1 bSfDch ilBzMz --medium').get_text()
                    elif get_bed :
                            bed = None
                            bed_a = get_bed.find('span',class_='Text-c11n-8-109-3__sc-aiai24-0 sc-czpcHH cEHZrB kZSqyh')
                            if bed_a:
                                bed = bed_a.get_text()

                    else:
                        bed = None
                        print(link)
                        print('skipping the element ')

                    full_bed = bed

                    # bathrooms
                    div = parse.find('button',{'aria-expanded':'false'})
                    bathrooms = div.find('span',class_='Text-c11n-8-112-0__sc-aiai24-0 styles__StyledValueText-fshdp-8-112-0__sc-12ivusx-1 fXfDch ilBzMz --medium')
                    bathrooms_2 = div.find('span',class_='Text-c11n-8-100-2__sc-aiai24-0 styles__StyledValueText-fshdp-8-112-0__sc-12ivusx-1 bSfDch ilBzMz --medium')
                    if bathrooms:
                        bath = bathrooms.get_text()

                    elif bathrooms_2:
                        bath = bathrooms_2.get_text()

                    else:
                        # bath = None
                        try:
                            div = soup.find_all('div',class_='Flex-c11n-8-100-2__sc-n94bjd-0 labXeO')[1]
                            bath = div.find('span',class_='Text-c11n-8-100-2__sc-aiai24-0 styles__StyledValueText-fshdp-8-112-0__sc-12ivusx-1 bSfDch ilBzMz --medium').get_text()

                        except Exception as e:
                            print(f'another bug found! {e}')
                            bath = None
                    full_bath = bath

                    # year built
                    path = parse.find("path", {"d": lambda v: v and v.startswith("M28.38")})
                    year_build = path.find_parent().find_next("span").get_text(strip=True)

                    #  square value
                    sq_val = parse.find_all('span',{'data-testid':'bed-bath-sqft-text__value'})
                    sq_feet = parse.find_all('span',class_='Text-c11n-8-112-0__sc-aiai24-0 styles__StyledValueText-fshdp-8-112-0__sc-12ivusx-1 fXfDch ilBzMz --medium')
                    sq_feet_1 = soup.find_all('div', class_='Flex-c11n-8-100-2__sc-n94bjd-0 labXeO')
                    if sq_val:
                        value = sq_val[2].get_text()
                    elif sq_feet_1:
                        value = sq_feet_1[2].get_text()
                    else:
                        value = sq_feet[2].get_text()

                    data = {'street':street if street else 'None',
                            'state':state if state else 'none',
                            'hyper_link':hyper_link if hyper_link else 'none',
                            'city':city if city else 'None',
                            'zip_code':zip_code.split("| MLS")[0].strip().replace('| Zillow','') if '| Zillow' in zip_code else zip_code.split("| MLS")[0].strip(),
                            'full_price':full_price.replace('from','') if 'from' in full_price else full_price,
                            'full_bed':full_bed if full_bed else 'none',
                            'full_bath':full_bath if full_bath else 'none',
                            'year_build':year_build if year_build else 'none',
                            'value':value if value else 'none'}

                    print(f'{count} -- {data}')
                    count+=1
                    save_csv([data], file_path=file_path)
                else:
                    print('no html')
            else:
                print('no link found! ')


def save_csv(data, file_path='zillow_Full_Data_8.csv'):
    if not data:
        return
    file_exists = os.path.exists(file_path)
    with open(file_path, 'a' if file_exists else 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        if not file_exists:
            writer.writeheader()
        writer.writerows(data)

    print(f"✅ Saved {len(data)} rows to {file_path}")


def make_url(page, city="tx", min_price=100000, min_mortgage=500, min_sqft=2500, lot_min=7350, lot_max=7460):
    query_state = {
        "pagination": {"currentPage": page},
        "isMapVisible": True,
        "mapBounds": {
            "west": -151.27313156249997,
            "east": -69.53485031249997,
            "south": 2.705790931410423,
            "north": 58.43841090034605
        },
        "mapZoom": 4,
        "usersSearchTerm": city.upper(),
        "regionSelection": [{"regionId": 54, "regionType": 2}],
        "filterState": {
            "sort": {"value": "globalrelevanceex"},
            "price": {"min": min_price, "max": None},
            "mp": {"min": min_mortgage, "max": None},
            "sqft": {"min": min_sqft, "max": None},
            "lot": {"min": lot_min, "max": lot_max, "units": None}
        },
        "isListVisible": True
    }

    encoded_query = urllib.parse.quote(json.dumps(query_state))
    return f"https://www.zillow.com/{city.lower()}/{page}_p/?searchQueryState={encoded_query}"

def main():
    for page in range(20):
        url = make_url(page)
        html = extract_data(url)
        all_link = extract_product_links(html)
        extract_info(all_link)

if __name__ =='__main__':
    main()

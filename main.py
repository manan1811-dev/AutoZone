from request import *
import xml.etree.ElementTree as ET
from db import *
from lxml import etree
import hashlib
import io
import gzip

create_product_detail_table()
create_database()
create_category_table()
create_product_url_table()

url = "https://www.autozone.com/sitemap_index.xml"

def add_page_save(page, page_name):
    folder_path = "C:/Users/manan.prajapati/Desktop/Practice/all_page_save/AutoZone"

    file_path = f"{folder_path}/{page_name}.xml.gz"

    with open(file_path, "wb") as f:
        f.write(page)

def get_product_url(data):
    tree = etree.fromstring(data)
    ns={"ns": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    data = tree.xpath("//ns:loc/text()",namespaces = ns)

    return data

data = request(url)
# root = ET.fromstring(data)

# ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

# urls = [
#     loc.text
#     for loc in root.findall('.//sm:loc', ns)
#     if 'az_pd_' in loc.text
# ]

# # insert_category_url(urls)

# all_category_url=fetch_category_url()
# print(len(all_category_url))

# count=0
# for a in all_category_url:
#     count+=1
#     print(count)
#     print("Scrapping::",a)
#     hash_page_name = hashlib.md5(a[-1].encode()).hexdigest()
#     # print(hash_page_name)
#     data=request_gzip(a[-1])
#     if data:
#         # print(data)
#         add_page_save(data,hash_page_name)
#         decode=io.BytesIO(data)
#         b = gzip._GzipReader(decode)
#         final_data=b.read()
#         links=get_product_url(final_data)
#         insert_product_url(links)
#         update_status(a)
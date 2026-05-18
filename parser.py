from db import *
from lxml import html
from request import *
import json
from models import *
from concurrent.futures import ThreadPoolExecutor

create_product_detail_table()

def add_page_save(page, sku):
    folder_path = "C:/Users/manan.prajapati/Desktop/Practice/all_page_save/autozone_json"

    file_path = f"{folder_path}/{sku}.json.gz"

    with open(file_path, "w") as f:
        json.dump(page,f)
# all_product_url=fetch_product_url()
# clean_urls = [u[0] for u in all_product_url]
# print()
# print(len(all_product_url))
url="https://www.autozone.com/p/303-products-multi-purpose-cleaner-30574/1460030"

def parser(url):
    data=request(url)
    tree=html.fromstring(data)
    json_text=tree.xpath("//script[@id='__NEXT_DATA__']/text()")
    for j in json_text:
        loaded_json=json.loads(j)
    all_data=loaded_json.get('props').get('pageProps').get('dehydratedState').get('queries')
    # print(all_data)
    for a in all_data:
        state=a.get('state').get('data')
        if isinstance(state,dict):
            product=state.get('product')
            if product:
                sku=product.get('itemId')
                name=product.get('itemDescription')
                part_numeber=product.get('partNumber')
                if product.get('brandId'):
                    brandId=product.get('brandId')
                if product.get('brandName'):
                    brandName=product.get('brandName')
                pro_des=product.get('marketingCopy')
                features_benefits=product.get('featuresAndBenefits')
                main_image=product.get('itemMediaUrl').get('defaultItemImageUrl')
                all_images=product.get('itemMediaUrl').get('productImages')
                videos=product.get('itemMediaUrl').get('videoUrls')

        if isinstance(state,list):
            for d in state:
                if isinstance(d,dict):
                    # print(d.get('skuNumber'))
                    if d.get('averageOverallRating'):
                        rating=d.get('averageOverallRating')
                    if d.get('totalReviewCount'):
                        reviews=d.get('totalReviewCount')
                    if d.get('ratingDistributionValues'):
                        ratingDistributionValues=d.get('ratingDistributionValues')
                    
                    if d.get('fulfillmentOptions'):
                        fulfillment_options = d.get('fulfillmentOptions')
                        for option in fulfillment_options:
                            group_label = option.get('groupLabel')
                            group_items = option.get('groupFulfillmentOptions', [])
                            for item in group_items:

                                if group_label == "Free In-Store Pick Up":
                                    store_stock = item.get('availableQty')

                                elif group_label == "Home Delivery":
                                    home_stock = item.get('availableQty')
                                    estimated_delivery_date = item.get('estimatedDeliveryDate')


    output={
        'product_url':url,
        'sku':sku,
        'name':name,
        'part_number':part_numeber,
        'brandid':brandId,
        'brandname':brandName,
        'description':pro_des,
        'features_benefits':features_benefits,
        'main_image':main_image,
        'images':all_images,
        'videos':videos,
        'rating':rating,
        'reviews':reviews,
        'ratingDistributionValues':ratingDistributionValues,
        'store_stock':store_stock,
        'home_stock':home_stock,
        'estimated_delivery_date':estimated_delivery_date
    }
    print(url)
    add_page_save(loaded_json,sku)
    # validated=ProductModel(**output)
    # with open('output.json','w',encoding='utf-8') as f:
    #     json.dump(output,f,indent=4,ensure_ascii=False)

    insert_product_detail(output)
    update_product_url_status(url)

parser(url)

# with ThreadPoolExecutor(max_workers=10) as e:
#     e.map(parser,clean_urls)
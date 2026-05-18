import mysql.connector

def create_database():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz"
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS Autozone")
    conn.close()

def get_connection():

    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="Autozone"
    )

def create_category_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS category_url (
            id INT AUTO_INCREMENT PRIMARY KEY,
            category_url TEXT,
            status varchar(25) default 'pending'
        )
    """)

    conn.commit()
    conn.close()

def insert_category_url(
    url_list
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO category_url(category_url,status)
    VALUES (%s,%s)
    """

    data = [(url,'pending') for url in url_list]

    cursor.executemany(query,data)
    conn.commit()
    conn.close()
    cursor.close()

def fetch_category_url():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    select category_url from category_url
    where status='pending'
    """

    cursor.execute(query)
    rows=cursor.fetchall()

    # print(len(rows))
    return rows

def create_product_url_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_url (
            id INT AUTO_INCREMENT PRIMARY KEY,
            product_url TEXT
        )
    """)

    conn.commit()
    conn.close()

def insert_product_url(
    url_list
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT IGNORE INTO  product_url(product_url)
    VALUES (%s)
    """

    data = [(url,) for url in url_list]

    cursor.executemany(query, data)
    conn.commit()
    conn.close()
    cursor.close()

def update_status(url):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE category_url 
    SET status="success"
    where category_url=%s
    """

    cursor.execute(query,url)
    conn.commit()
    conn.close()
    cursor.close()

def fetch_product_url():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    select product_url from product_url
    where status='pending'
    """

    cursor.execute(query)
    rows=cursor.fetchall()

    # print(len(rows))
    return rows

def create_product_detail_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_details (
            id INT AUTO_INCREMENT PRIMARY KEY,
            sku VARCHAR(50) UNIQUE,
            name TEXT,
            part_number VARCHAR(50),
            brand_id VARCHAR(50),
            brand_name VARCHAR(100),
            description TEXT,

            features_benefits JSON,
            images JSON,
            rating_distribution JSON,

            main_image TEXT,
            videos JSON,

            rating DECIMAL(10,2),
            reviews INT,

            store_stock INT DEFAULT 0,
            home_stock INT DEFAULT 0,
            estimated_delivery_date VARCHAR(100)
        )
    """)

    conn.commit()
    conn.close()

import json

def insert_product_detail(data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO product_details (
            sku, name, part_number,
            brand_id, brand_name,
            description,
            features_benefits, images, rating_distribution,
            main_image, videos,
            rating, reviews,
            store_stock, home_stock,
            estimated_delivery_date
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            name = VALUES(name),
            part_number = VALUES(part_number),
            brand_id = VALUES(brand_id),
            brand_name = VALUES(brand_name),
            description = VALUES(description),
            features_benefits = VALUES(features_benefits),
            images = VALUES(images),
            rating_distribution = VALUES(rating_distribution),
            main_image = VALUES(main_image),
            videos = VALUES(videos),
            rating = VALUES(rating),
            reviews = VALUES(reviews),
            store_stock = VALUES(store_stock),
            home_stock = VALUES(home_stock),
            estimated_delivery_date = VALUES(estimated_delivery_date)
    """

    cursor.execute(query, (
        data.get("sku"),
        data.get("name"),
        data.get("part_number"),
        data.get("brandid"),
        data.get("brandname"),
        data.get("description"),

        json.dumps(data.get("features_benefits", [])),
        json.dumps(data.get("images", [])),
        json.dumps(data.get("ratingDistributionValues", [])),

        data.get("main_image"),
        json.dumps(data.get("videos")) if data.get("videos") else None,

        data.get("rating"),
        data.get("reviews"),

        data.get("store_stock", 0),
        data.get("home_stock", 0),
        data.get("estimated_delivery_date")
    ))

    conn.commit()
    conn.close()

def update_product_url_status(url):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE product_url 
    SET status="success"
    where product_url=%s
    """

    cursor.execute(query,url)
    conn.commit()
    conn.close()
    cursor.close()
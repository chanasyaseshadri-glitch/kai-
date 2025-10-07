from flask import Flask, render_template, request, jsonify
import sqlite3
import os

app = Flask(__name__, static_folder='static', template_folder=os.path.dirname(__file__))

def init_db():
    db_path = 'skincare.db'
    if os.path.exists(db_path):
        os.remove(db_path)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    sql = """
CREATE TABLE Products (
product_id INT PRIMARY KEY,
name VARCHAR(255) NOT NULL,
description TEXT,
price_range VARCHAR(50),
mrp DECIMAL(10, 2)
);

CREATE TABLE Skin_Types (
skin_type_id INT PRIMARY KEY,
skin_type_name VARCHAR(50) NOT NULL
);

CREATE TABLE Skin_Concerns (
skin_concern_id INT PRIMARY KEY,
skin_concern_name VARCHAR(50) NOT NULL
);

CREATE TABLE Allergy_Ingredients (
allergy_id INT PRIMARY KEY,
ingredient_name VARCHAR(100) NOT NULL
);

CREATE TABLE Purchase_Locations (
location_id INT PRIMARY KEY,
location_name VARCHAR(100) NOT NULL
);

CREATE TABLE Product_Skin_Types (
product_id INT,
skin_type_id INT,
FOREIGN KEY (product_id) REFERENCES Products(product_id),
FOREIGN KEY (skin_type_id) REFERENCES Skin_Types(skin_type_id),
PRIMARY KEY (product_id, skin_type_id)
);

CREATE TABLE Product_Skin_Concerns (
product_id INT,
skin_concern_id INT,
FOREIGN KEY (product_id) REFERENCES Products(product_id),
FOREIGN KEY (skin_concern_id) REFERENCES Skin_Concerns(skin_concern_id),
PRIMARY KEY (product_id, skin_concern_id)
);

CREATE TABLE Product_Allergy_Ingredients (
product_id INT,
allergy_id INT,
FOREIGN KEY (product_id) REFERENCES Products(product_id),
FOREIGN KEY (allergy_id) REFERENCES Allergy_Ingredients(allergy_id),
PRIMARY KEY (product_id, allergy_id)
);

CREATE TABLE Product_Purchase_Locations (
product_id INT,
location_id INT,
FOREIGN KEY (product_id) REFERENCES Products(product_id),
FOREIGN KEY (location_id) REFERENCES Purchase_Locations(location_id),
PRIMARY KEY (product_id, location_id)
);

ALTER TABLE Products ADD Purchase_Link VARCHAR(255);

ALTER TABLE Products ADD Image_Link VARCHAR(255);

INSERT INTO Skin_Types (skin_type_id, skin_type_name)
VALUES
(101, 'Dry'),
(102, 'Oily'),
(103, 'Combination'),
(104, 'Normal'),
(105, 'Acne Prone'),
(106, 'Sensitive');

INSERT INTO Allergy_Ingredients (allergy_id, ingredient_name)
VALUES
(201, 'Fragrances'),
(202, 'Natural Rubber/Latex'),
(203, 'Nickel'),
(204, 'Dyes'),
(205, 'N/A');

INSERT INTO Skin_Concerns (skin_concern_id, skin_concern_name)
VALUES
(301, 'Aging'),
(302, 'Dullness'),
(303, 'Dark Circles'),
(304, 'Dark Spots'),
(305, 'Dryness'),
(306, 'Uneven Skin Tone'),
(307, 'Sun Damage'),
(308, 'Rough Texture'),
(309, 'Milia'),
(310, 'Ingrown Hair'),
(311, 'Hormonal Acne'),
(312, 'Whiteheads'),
(313, 'Blackheads'),
(314, 'Cystic Acne'),
(315, 'Pimples'),
(316, 'Barrier Repair');

INSERT INTO Products (product_id, name, description, price_range, mrp, Purchase_Link, Image_Link)
VALUES
(1, 'Cetaphil Cleanser', 'A gentle cleanser for your skin', 'Cheap', 250.00, 'https://www.nykaa.com/cetaphil-cleansing-lotion/p/22032?productId=22032&pps=1&skuId=22031', 'https://images-static.nykaa.com/media/catalog/product/b/b/bb34c99NYCETA0000010_2401248.jpg'),
(2, 'The Ordinary Niacinamide Serum', 'A serum', 'Mid-Range', 550.00, 'https://www.nykaa.com/the-ordinary-niacinamide-10percent-zinc-1percent/p/5003164', 'https://images-static.nykaa.com/media/catalog/product/3/4/34f0fa0THECI00000026_g.jpg'),
(3, 'Versed Dew Point Moisturizing Gel-Cream', 'A moisturiser', 'Expensive', 1330.00, 'https://www.nykaa.com/versed-dew-point-moisturizing-gel-cream/p/8529081?skuId=8529045', 'https://images-static.nykaa.com/media/catalog/product/8/9/89566e9VERSE00000006_1May19.jpg'),
(4, 'La Roche-Posay Effaclar Purifying Foaming Gel', 'Purifying cleanser for oily skin', 'Mid-Range', 700.00, 'https://www.laroche-posay.in/effaclar-purifying-foaming-gel', 'https://www.laroche-posay.in/media/catalog/product/cache/1/image/600x600/9df78eab33525d08d6e5fb8d27136e95/e/f/effaclar-purifying-foaming-gel.jpg'),
(5, 'Neutrogena Hydro Boost Water Gel', 'Hydrating gel moisturizer', 'Mid-Range', 900.00, 'https://www.neutrogena.com/hydro-boost-water-gel', 'https://images.neutrogena.com/media/skuimages/30152.jpg'),
(6, 'CeraVe Moisturizing Cream', 'Rich moisturizing cream for dry skin', 'Mid-Range', 1200.00, 'https://www.cerave.com/skincare/moisturizers/moisturizing-cream', 'https://www.cerave.com/-/media/project/microsites/cerave/product-images/moisturizing-cream/moisturizing-cream-340g.png'),
(7, 'Paula''s Choice 2% BHA Liquid Exfoliant', 'Exfoliant for acne-prone skin', 'Expensive', 1500.00, 'https://www.paulaschoice.com/2-percent-bha-liquid-exfoliant/201.html', 'https://www.paulaschoice.com/on/demandware.static/-/Sites-pc-master-catalog/default/dw3a3a3a3a/images/products/201.jpg'),
(8, 'The Inkey List Vitamin C Serum', 'Brightening vitamin C serum', 'Mid-Range', 800.00, 'https://www.theinkeylist.com/products/vitamin-c-serum', 'https://cdn.shopify.com/s/files/1/0275/6089/7119/products/vitamin-c-serum_1024x1024.jpg'),
(9, 'Bioderma Sensibio H2O Micellar Water', 'Gentle cleansing water for sensitive skin', 'Mid-Range', 600.00, 'https://www.bioderma.com/en/our-products/sensibio/sensibio-h2o', 'https://www.bioderma.com/sites/default/files/styles/product/public/product-images/sensibio-h2o.png'),
(10, 'EltaMD UV Clear Broad-Spectrum SPF 46', 'Sunscreen for sensitive and acne-prone skin', 'Expensive', 3500.00, 'https://eltamd.com/products/uv-clear-broad-spectrum-spf-46', 'https://cdn.shopify.com/s/files/1/0275/6089/7119/products/uv-clear-spf-46_1024x1024.jpg'),
(11, 'CeraVe Facial Moisturizing Lotion AM', 'Daily moisturizer with SPF 30', 'Mid-Range', 1400.00, 'https://www.cerave.com/skincare/moisturizers/facial-moisturizing-lotion-am', 'https://www.cerave.com/-/media/project/microsites/cerave/product-images/facial-moisturizing-lotion-am/facial-moisturizing-lotion-am-89ml.png'),
(12, 'The Ordinary Hyaluronic Acid 2% + B5', 'Hydrating serum with hyaluronic acid', 'Cheap', 600.00, 'https://www.nykaa.com/the-ordinary-hyaluronic-acid-2-b5/p/5003165', 'https://images-static.nykaa.com/media/catalog/product/3/4/34f0fa0THECI00000027_g.jpg');

INSERT INTO Product_Skin_Types (product_id, skin_type_id)
VALUES
(1, 101),
(1, 105),
(2, 103),
(2, 106),
(3, 102),
(3, 105);

INSERT INTO Product_Skin_Concerns (product_id, skin_concern_id)
VALUES
(1, 301),
(1, 302),
(1, 305),
(1, 315),
(2, 306),
(2, 311),
(2, 312),
(3, 308),
(3, 309),
(3, 304),
(3, 314),
(3, 316),
(3, 303),
(1, 313),  -- Added Blackheads to product 1
(2, 315),  -- Added Pimples to product 2 for better coverage
(11, 305), -- Added moisturizer for Dryness
(11, 316), -- Added moisturizer for Barrier Repair
(12, 305), -- Added serum for Dryness
(12, 302); -- Added serum for Dullness

INSERT INTO Product_Allergy_Ingredients (product_id, allergy_id)
VALUES
(1, 201),
(1, 202),
(2, 205),
(3, 203),
(3, 204);
    """
    cursor.executescript(sql)
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/concerns')
def get_concerns():
    conn = sqlite3.connect('skincare.db')
    cursor = conn.cursor()
    cursor.execute("SELECT skin_concern_name FROM Skin_Concerns")
    concerns = [row[0] for row in cursor.fetchall()]
    conn.close()
    return jsonify(concerns)

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    concerns = data.get('problems', [])
    if not concerns:
        return jsonify({'routine': 'No concerns selected.'})
    conn = sqlite3.connect('skincare.db')
    cursor = conn.cursor()
    placeholders = ','.join('?' * len(concerns))
    query = f"""
    SELECT p.name, p.description, p.mrp, p.price_range, p.Purchase_Link, p.Image_Link,
    GROUP_CONCAT(DISTINCT sc.skin_concern_name) as concerns,
    COUNT(DISTINCT sc.skin_concern_name) as match_count
    FROM Products p
    JOIN Product_Skin_Concerns psc ON p.product_id = psc.product_id
    JOIN Skin_Concerns sc ON psc.skin_concern_id = sc.skin_concern_id
    WHERE sc.skin_concern_name IN ({placeholders})
    GROUP BY p.product_id
    ORDER BY match_count DESC
    """
    cursor.execute(query, concerns)
    products = cursor.fetchall()
    conn.close()
    product_list = []
    for prod in products:
        product_list.append({
            'name': prod[0],
            'description': prod[1],
            'mrp': prod[2],
            'price_range': prod[3],
            'purchase_link': prod[4],
            'image_link': prod[5],
            'concerns': prod[6]
        })
    response = {'products': product_list}
    if data.get('skin_analysis'):
        response['note'] = "For better results, consider skin analysis."
    return jsonify(response)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)

"""
Run this script once to populate the database with sample data for your demo.
This version seeds a large clothing-store catalog across 17 brands:
Levi's, Pepe Jeans, Allen Solly, Louis Philippe, Rare Rabbit, Tommy Hilfiger,
Guess, Biba, Manyavar, Zara, Zudio, H&M, Forever 21, Vero Moda, Jack & Jones,
FabIndia, and W for Woman.

Each product includes an image_url (hosted on Unsplash) so the frontend can
display a real product photo.

Usage:
    python -m app.seed

Note: this script only CREATES users that don't already exist, but it WILL
add products and warehouse entries every time you run it (so running it
twice gives you duplicate products). For a clean slate, delete store.db
first, then run this script.
"""

from app.db.base import Base, engine, SessionLocal
from app.models import user, product, order, warehouse  # noqa: F401
from app.repository.user import create_user, get_user_by_username
from app.repository.product import create_product
from app.repository.warehouse import create_warehouse_entry
from app.schemas.user import UserCreate
from app.schemas.product import ProductCreate
from app.schemas.warehouse import WarehouseCreate

Base.metadata.create_all(bind=engine)


def run_seed():
    db = SessionLocal()
    try:
        if not get_user_by_username(db, "admin"):
            create_user(db, UserCreate(username="admin", password="admin123", role="admin"))
            print("Created user: admin / admin123 (role=admin)")

        if not get_user_by_username(db, "alice"):
            create_user(db, UserCreate(username="alice", password="alice123", role="customer"))
            print("Created user: alice / alice123 (role=customer)")

        if not get_user_by_username(db, "raj"):
            create_user(db, UserCreate(username="raj", password="raj123", role="employee"))
            print("Created user: raj / raj123 (role=employee)")

        sample_products = [
            ProductCreate(
                name="Levi's 511 Slim Fit Jeans", description="Men's slim fit stretch denim, indigo wash",
                price=3499.0, quantity_in_stock=45,
                image_url="https://images.unsplash.com/photo-1542272604-787c3835535d?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Levi's 501 Original Jeans", description="Classic straight fit, rigid denim",
                price=3999.0, quantity_in_stock=38,
                image_url="https://images.unsplash.com/photo-1602293589930-45821b8a3d61?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Levi's Trucker Jacket", description="Iconic denim jacket, medium wash",
                price=4999.0, quantity_in_stock=20,
                image_url="https://images.unsplash.com/photo-1551028719-00167b16eac5?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Pepe Jeans Skinny Fit Denim", description="Women's high-rise skinny jeans",
                price=2999.0, quantity_in_stock=35,
                image_url="https://images.unsplash.com/photo-1541099649105-f69ad21f3246?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Pepe Jeans Logo Tee", description="Cotton crew-neck t-shirt with chest logo",
                price=1299.0, quantity_in_stock=60,
                image_url="https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Pepe Jeans Hooded Sweatshirt", description="Fleece-lined pullover hoodie",
                price=2799.0, quantity_in_stock=25,
                image_url="https://images.unsplash.com/photo-1556821840-3a63f95609a7?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Allen Solly Formal Shirt", description="Men's slim fit cotton formal shirt, white",
                price=1799.0, quantity_in_stock=50,
                image_url="https://images.unsplash.com/photo-1598033129183-c4f50c736f10?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Allen Solly Chinos", description="Men's tapered fit cotton chinos, khaki",
                price=2199.0, quantity_in_stock=40,
                image_url="https://images.unsplash.com/photo-1473966968600-fa801b869a1a?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Allen Solly Blazer", description="Men's slim fit blazer, navy",
                price=5499.0, quantity_in_stock=15,
                image_url="https://images.unsplash.com/photo-1593032465175-481ac7f401a0?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Louis Philippe Formal Shirt", description="Men's premium cotton formal shirt, sky blue",
                price=2499.0, quantity_in_stock=42,
                image_url="https://images.unsplash.com/photo-1620012253295-c15cc3e65df4?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Louis Philippe Suit Set", description="Men's 2-piece tailored suit, charcoal grey",
                price=12999.0, quantity_in_stock=8,
                image_url="https://images.unsplash.com/photo-1593030103066-0093718efeb9?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Louis Philippe Leather Belt", description="Genuine leather formal belt, black",
                price=1499.0, quantity_in_stock=55,
                image_url="https://images.unsplash.com/photo-1624222247344-550fb60583dc?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Rare Rabbit Printed Shirt", description="Men's relaxed fit printed cotton shirt",
                price=2999.0, quantity_in_stock=30,
                image_url="https://images.unsplash.com/photo-1596755094514-f87e34085b2c?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Rare Rabbit Bomber Jacket", description="Lightweight quilted bomber jacket",
                price=4499.0, quantity_in_stock=18,
                image_url="https://images.unsplash.com/photo-1551028719-00167b16eac5?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Tommy Hilfiger Polo Tee", description="Men's classic fit cotton pique polo",
                price=3499.0, quantity_in_stock=33,
                image_url="https://images.unsplash.com/photo-1571945153237-4929e783af4a?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Tommy Hilfiger Logo Sweatshirt", description="Unisex crew-neck sweatshirt with flag logo",
                price=4299.0, quantity_in_stock=22,
                image_url="https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Tommy Hilfiger Chino Shorts", description="Men's regular fit cotton shorts",
                price=2599.0, quantity_in_stock=28,
                image_url="https://images.unsplash.com/photo-1591195853828-11db59a44f6b?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Guess Skinny Jeans", description="Women's mid-rise skinny fit jeans",
                price=4999.0, quantity_in_stock=20,
                image_url="https://images.unsplash.com/photo-1551854838-212c50b4c184?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Guess Logo T-Shirt", description="Women's fitted tee with triangle logo",
                price=2299.0, quantity_in_stock=37,
                image_url="https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Guess Crossbody Bag", description="Faux-leather crossbody bag with logo hardware",
                price=6999.0, quantity_in_stock=12,
                image_url="https://images.unsplash.com/photo-1591561954557-26941169b49e?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Biba Printed Kurta", description="Women's cotton A-line printed kurta",
                price=1999.0, quantity_in_stock=48,
                image_url="https://images.unsplash.com/photo-1610030469983-98e550d6193c?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Biba Anarkali Suit Set", description="3-piece embroidered anarkali suit set",
                price=4499.0, quantity_in_stock=16,
                image_url="https://images.unsplash.com/photo-1583391733956-6c78276477e2?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Biba Palazzo Pants", description="Women's flared palazzo pants, solid color",
                price=1399.0, quantity_in_stock=44,
                image_url="https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Manyavar Embroidered Sherwani", description="Men's silk-blend sherwani with zari embroidery, festive wear",
                price=8999.0, quantity_in_stock=14,
                image_url="https://images.unsplash.com/photo-1610189844058-d9778f0e8786?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Manyavar Silk Kurta Pajama Set", description="Men's traditional silk kurta with pajama, festive collection",
                price=4999.0, quantity_in_stock=26,
                image_url="https://images.unsplash.com/photo-1622445275576-721325763afe?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Manyavar Bandhgala Jacket", description="Men's tailored bandhgala jacket, wedding wear",
                price=7499.0, quantity_in_stock=10,
                image_url="https://images.unsplash.com/photo-1617137968427-85924c800a22?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Manyavar Nehru Jacket", description="Men's brocade Nehru jacket, festive wear",
                price=3499.0, quantity_in_stock=20,
                image_url="https://images.unsplash.com/photo-1617137968427-85924c800a22?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Zara Oversized Blazer", description="Women's oversized tailored blazer, beige",
                price=5999.0, quantity_in_stock=18,
                image_url="https://images.unsplash.com/photo-1551488831-00ddcb6c6bd3?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Zara Pleated Midi Skirt", description="Women's satin pleated midi skirt",
                price=3299.0, quantity_in_stock=24,
                image_url="https://images.unsplash.com/photo-1583496661160-fb5886a13d77?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Zara Ribbed Knit Sweater", description="Unisex ribbed knit pullover sweater",
                price=2999.0, quantity_in_stock=31,
                image_url="https://images.unsplash.com/photo-1576871337622-98d48d1cf531?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Zudio Oversized Graphic Tee", description="Unisex oversized cotton t-shirt with front print",
                price=499.0, quantity_in_stock=70,
                image_url="https://images.unsplash.com/photo-1576566588028-4147f3842f27?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Zudio Wide-Leg Trousers", description="Women's high-waist wide-leg cotton trousers",
                price=899.0, quantity_in_stock=42,
                image_url="https://images.unsplash.com/photo-1551489186-cf8726f514f8?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="H&M Ribbed Tank Top", description="Women's fitted ribbed cotton-blend tank top",
                price=799.0, quantity_in_stock=55,
                image_url="https://images.unsplash.com/photo-1554568218-0f1715e72254?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="H&M Relaxed Fit Shirt", description="Men's relaxed fit cotton poplin shirt, striped",
                price=1499.0, quantity_in_stock=38,
                image_url="https://images.unsplash.com/photo-1598033129183-c4f50c736f10?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Forever 21 Floral Wrap Dress", description="Women's short-sleeve floral print wrap dress",
                price=1999.0, quantity_in_stock=27,
                image_url="https://images.unsplash.com/photo-1487222477894-8943e31ef7b2?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Forever 21 Denim Mini Skirt", description="Women's high-rise raw-hem denim mini skirt",
                price=1299.0, quantity_in_stock=33,
                image_url="https://images.unsplash.com/photo-1583496661160-fb5886a13d77?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Vero Moda Satin Slip Dress", description="Women's sleeveless satin slip dress, midi length",
                price=2999.0, quantity_in_stock=21,
                image_url="https://images.unsplash.com/photo-1496747611176-843222e1e57c?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Vero Moda Cropped Denim Jacket", description="Women's cropped fit denim jacket, light wash",
                price=2799.0, quantity_in_stock=24,
                image_url="https://images.unsplash.com/photo-1551028719-00167b16eac5?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Jack & Jones Slim Fit Jeans", description="Men's slim fit jeans, dark indigo wash",
                price=2499.0, quantity_in_stock=40,
                image_url="https://images.unsplash.com/photo-1542272604-787c3835535d?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="Jack & Jones Quilted Vest", description="Men's sleeveless quilted puffer vest",
                price=2999.0, quantity_in_stock=19,
                image_url="https://images.unsplash.com/photo-1591047139829-d91aecb6caea?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="FabIndia Block Print Kurta", description="Men's cotton block-print kurta, traditional handcraft",
                price=1899.0, quantity_in_stock=36,
                image_url="https://images.unsplash.com/photo-1622445275576-721325763afe?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="FabIndia Hand-Embroidered Dupatta", description="Women's cotton dupatta with hand embroidery",
                price=1299.0, quantity_in_stock=30,
                image_url="https://images.unsplash.com/photo-1610030469983-98e550d6193c?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="W for Woman Printed Co-ord Set", description="Women's 2-piece printed kurta and palazzo co-ord set",
                price=2599.0, quantity_in_stock=29,
                image_url="https://images.unsplash.com/photo-1583391733956-6c78276477e2?q=80&w=700&auto=format&fit=crop",
            ),
            ProductCreate(
                name="W for Woman Embellished Tunic", description="Women's straight-fit tunic with mirror-work embellishment",
                price=1799.0, quantity_in_stock=25,
                image_url="https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?q=80&w=700&auto=format&fit=crop",
            ),
        ]

        created_products = []
        for p in sample_products:
            created_products.append(create_product(db, p))
        print(f"Created {len(sample_products)} clothing products across 17 brands.")

        locations = ["Hyderabad - Bay 1", "Eluru - Bay 2"]
        warehouse_count = 0
        for i, prod in enumerate(created_products):
            location = locations[i % len(locations)]
            split_qty = max(prod.quantity_in_stock // 2, 1)
            create_warehouse_entry(
                db,
                WarehouseCreate(location=location, product_id=prod.id, stock_quantity=split_qty),
            )
            warehouse_count += 1
        print(f"Created {warehouse_count} warehouse stock entries across {len(locations)} locations.")

        print("\nSeeding complete! You can now log in with:")
        print("  username: admin   password: admin123   (role: admin)")
        print("  username: raj     password: raj123      (role: employee)")
        print("  username: mounika  password: mouni123    (role: customer)")
    finally:
        db.close()


if __name__ == "__main__":
    run_seed()

from extract.users_extractor import extract_users

from .products_extractor import extract_products
from .orders_extractor import extract_orders

def extract_all():
    users_df = extract_users()
    products_df = extract_products()
    orders_df = extract_orders()
    return users_df, products_df, orders_df

from fastapi import FastAPI, HTTPException,Query,Path
from service.products import get_all_products

app = FastAPI()

@app.get("/")
def root():
    return {"Message" :" welcome to fastapi"}

# @app.get("/products")
# def get_products():
#     return get_all_products()

# @app.get('/products')
# def list_products(
#     name: str=Query(
#         default=None,
#         min_length=1,
#         max_length=20,
#         description='Search by product name ( case insensitive)',
#     )
# ):
#     products = get_all_products()

#     if name:
#         needle = name.strip().lower()
#         products = [p for p in products if needle in p.get('name', "").lower()]

#         if not products:
#             raise HTTPException(
#                 status_code=404, detail=f'No product found matching anme = {name}'
#             )
        
#         total = len(products)
    
#     return {'total': total, 'items': products}


@app.get('/products')
def get_product_list(
    name: str =Query(
        default=None,
        min_length=1,
        max_length=40,
        description='this is your products',
    ),
    sort_by_price : bool = Query(
        default=False,
        description='sort products by price'
    ),
    order : str = Query(
        default='asc', description='sort products when sort_by_price=True (asc, desc)'
    ),
    limit: int = Query(
        default=10,
        ge=1,
        le=100
    ),
    offset : int = Query(
        default=2,
        ge=0,
        description='pagination offset'
    )
    ):
    products = get_all_products()

    if name:
        needle = name.strip().lower()

        products = [p for p in products if needle in p.get('name','').lower()]

    if not products:
        raise HTTPException(status_code=404, detail='Products not found')
    
    if sort_by_price:
        reverse = order=='desc'
        products = sorted(products , key = lambda p: p.get('price',0), reverse=reverse)


    total = len(products)

    products = products[offset: offset+limit]

    return {'total': total, 'limit':limit, 'items':products}


@app.get("/products/{product_id}")
def get_product_by_id(
    product_id:str = Path(
        ...,
        min_length=36,
        max_length=36,
        description='uuid of the product',
        example='269229c2-7be6-4a24-b689-5a392d57757b'
    )
):
    products = get_all_products()

    for product in products:
        if product['id'] == product_id:
            return product
    raise HTTPException(status_code=404, detail='!Product not found')


class Product:

    def __init__(
        self,
        product_name,
        category,
        supplier,
        quantity,
        cost,
        price,
        reorder_level
    ):

        self.product_name = product_name
        self.category = category
        self.supplier = supplier
        self.quantity = quantity
        self.cost = cost
        self.price = price
        self.reorder_level = reorder_level
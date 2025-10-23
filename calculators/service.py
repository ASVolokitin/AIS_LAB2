from entities.Ingredient import Ingredient

def calculate_ingredients(ingredients: list[Ingredient], amount: int):
    result = []
    for ingredient in ingredients:
        result.append(Ingredient(ingredient.ingredient, ingredient.amount * amount))
    return result

def calculate_time_to_produce(time_to_produce_one_product, product_amount, places):
    iterations = product_amount // places + int(bool(product_amount % places))
    return iterations * time_to_produce_one_product

def calculate_money_to_buy_animals():
    pass
from calculators.service import calculate_ingredients, calculate_time_to_produce
from exceptions.BlankQueryResponseException import BlankQueryResponseException
from exceptions.ParseRequestException import ParseRequestException
from queries.repository import get_animal_by_good, get_animal_cost, get_classes, get_individuals_by_classname, get_ingredients, get_max_animal_amount, get_product_cost, get_production_time, get_shelter_by_animal, get_shelter_cost
from utils import get_next_word

obstacles = {"Bush": "Axe", "Tree": "Saw", "Swamp": "Shovel", "Stone": "Dynamite"}

def parse_request(request):
    req = request.lower()
    try:
        if req == "class list":
            print(get_classes())
            return
            
        
        if req == "entity list":
            classname = input("Enter class name: ")
            print(get_individuals_by_classname(classname))
            return
        
        if "how long" in req:
            product_amount = get_next_word(request, "produce")
            if product_amount == None or int(product_amount) == None:
                raise ParseRequestException.add_comment("'product amount' value could not be recognized")
            product_amount = int(product_amount)
            product = get_next_word(request, "of")
            if product == None:
                raise ParseRequestException.add_comment("'product' value could not be recognized")
            if product_amount == 1:
                print(f"It would take {get_production_time(product)} minutes.")
                return
            if product_amount > 1:
                producer_amount = get_next_word(request, "with")
                if producer_amount == None or int(producer_amount) == None:
                    raise ParseRequestException.add_comment("'producer_amount' value could not be recognized")
                producer_amount = int(producer_amount)
                production_time = get_production_time(product)
                print(f"It would take {calculate_time_to_produce(production_time, product_amount, producer_amount)} minutes.")
                return
        
        if "which animal produces" in req:
            product = get_next_word(request, "produces")
            if product == None:
                raise ParseRequestException.add_comment("'product' value could not be recognized")
            print(f"{get_animal_by_good(product)} produces {product}.")
            return
        
        if "how many materials" in req:
            product_amount = get_next_word(request, "produce")
            if product_amount is None or int(product_amount) is None:
                raise ParseRequestException.add_comment("'product_amount' value could not be recognized")
            product_amount = int(product_amount)
            product = get_next_word(request, "of")
            if product == None:
                raise ParseRequestException.add_comment("'product' value could not be recognized")
            
            ingredients = get_ingredients(product)
            ingredients = calculate_ingredients(ingredients, product_amount)
            print(f"It would take:")
            for ingredient in ingredients:
                print(f" - {ingredient.ingredient}: {ingredient.amount}")
            return
        
        if "how much money" in req:
            
            if "earn" in req:
                product_amount = get_next_word(request, "from")
                if product_amount == None or int(product_amount) == None:
                    raise ParseRequestException.add_comment("'product amount' value could not be recognized")
                product_amount = int(product_amount)
                product = get_next_word(request, "of")
                if product == None:
                    raise ParseRequestException.add_comment("'product' value could not be recognized")
                
                production_cost = get_product_cost(product)
                
                print(f"You would earn from {production_cost.min_cost * product_amount} to {production_cost.max_cost * product_amount} coins. (Default: {production_cost.default_cost * product_amount})")
                    
                return
            
            if "clear" in req:
                
                product_amount = get_next_word(request, "from")
                if product_amount == None or int(product_amount) == None:
                    raise ParseRequestException.add_comment("'product amount' value could not be recognized")
                product_amount = int(product_amount)
                product = get_next_word(request, "of")
                if product == None:
                    raise ParseRequestException.add_comment("'product' value could not be recognized")
                
                if product not in obstacles.keys():
                    print(f"You can't remove the obstacle {product}.")
                    return
                
                min_cost = get_product_cost(obstacles[product]).default_cost * product_amount
                print(f"You will need {min_cost} coins.")
                
                
                return
            
            if "animals" in req:
                animal_amount = get_next_word(request, "buy")
                if animal_amount == None or int(animal_amount) == None:
                    raise ParseRequestException.add_comment("'animal amount' value could not be recognized")
                animal_amount = int(animal_amount)
                animal = get_next_word(request, "type")
                if animal == None:
                    raise ParseRequestException.add_comment("'animal' value could not be recognized")
                
                user_level = int(input("Enter your level: "))
                
                max_animal_amount = get_max_animal_amount(user_level, animal)
                if max_animal_amount < animal_amount:
                    print(f"Note that with your level you are able to buy not more than {max_animal_amount} animals. ({animal})")
                    
                
                shelter = get_shelter_by_animal(animal)
                shelter_cost = get_shelter_cost(shelter)
                
                animal_costs = get_animal_cost(animal)
                
                final_cost = shelter_cost + animal_amount * animal_costs.first_cost
                print(f"You will need {final_cost} coins.")
                
        
        else:
            print("Sorry, the command could not be parsed.")
            return 
        
    except (ValueError, ParseRequestException, BlankQueryResponseException) as e:
        print(e)
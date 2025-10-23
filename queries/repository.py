from rdflib import Graph, Namespace
from rdflib.namespace import RDF, RDFS, OWL

from entities.Cost import Cost
from entities.AnimalCost import AnimalCost
from entities.Ingredient import Ingredient
from exceptions.BlankQueryResponseException import BlankQueryResponseException

g = Graph()
g.parse("hayday.owl")

HAYDAY = Namespace("http://www.semanticweb.org/sasha/ontologies/2025/8/hayday#")
g.bind("hayday", HAYDAY)

prefix = "PREFIX : <http://www.semanticweb.org/sasha/ontologies/2025/8/hayday#>"

def get_classes():
    query = f"""
        SELECT DISTINCT ?classname
        WHERE {{
        {{ ?classname a rdfs:Class }}
        UNION
        {{ ?classname a owl:Class }}
        }}
        ORDER BY ?class
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Classes", "ontology")
    
    result = [x.classname for x in result] # type: ignore
    result = [str(item).rsplit('#', 1)[-1] for item in result]
    return result # type: ignore
    

def get_individuals_by_classname(classname):
    query = f"""
        SELECT 
            ?individual
        WHERE {{
        ?individual rdf:type :{classname} .
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Individuals", classname)
    
    result = [x.individual for x in result] # type: ignore
    result = [str(item).rsplit('#', 1)[-1] for item in result]
    return result # type: ignore

def get_ingredients(product):

    query = f"""
        SELECT 
            (REPLACE(STR(?ingredient), "^.*#", "") as ?ingredient_name)
            ?amount
        WHERE {{
            ?component :requiresIngredientToProduce ?ingredient .
            ?component :isProducingComponentOf :{product} .
            ?component :requiresAmountToProduce ?amount .
        }}
        """

    result = g.query(prefix + query)
    ingredients = []
    if len(result) == 0:
        raise BlankQueryResponseException("Recipe", product) 
    for row in result:
        ingredients.append(Ingredient(row.ingredient_name, int(row.amount)))  # type: ignore
    return ingredients


def get_production_time(product):
    query = f"""
        SELECT ?product ?time
        WHERE {{
            VALUES ?baseClass {{ :Product :AnimalGood :Crop }}
            
            ?product rdf:type/rdfs:subClassOf* ?baseClass .
            ?product :requiresMinutesToProduce ?time
            FILTER(REGEX(STR(?product), "(#|/|:){product}$"))
        }}
        """
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Production time", product) 
    return (int(list(result)[0].time)) # type: ignore

def get_max_animal_amount(level, animal):
    query = f"""
        SELECT ?levelFirst ?levelSecond ?levelThird ?accomodates
        WHERE {{
            ?animal :livesIn ?shelter .
            ?shelter :requiresLevelToBuyShelterFirst ?levelFirst .
            ?shelter :requiresLevelToBuyShelterSecond ?levelSecond .
            ?shelter :requiresLevelToBuyShelterThird ?levelThird .
            ?shelter :accomodatesAnimals ?accomodates .

        FILTER(REGEX(STR(?animal), "(#|/|:){animal}$"))
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Maximum animal amount", animal) 

    levelFirst = int(list(result)[0].levelFirst) # type: ignore
    levelSecond = int(list(result)[0].levelSecond) # type: ignore
    levelThird = int(list(result)[0].levelThird) # type: ignore
    accomodates = int(list(result)[0].accomodates) # type: ignore
    
    if level < levelFirst: return 0
    if level < levelSecond: return accomodates
    if level < levelThird: return accomodates * 2
    return accomodates * 3
    

def get_product_cost(product):
    query = f"""
        SELECT ?minCost ?defaultCost ?maxCost
        WHERE {{
            ?product :costsMin ?minCost .
            ?product :costsDefault ?defaultCost .
            ?product :costsMax ?maxCost .
        FILTER(REGEX(STR(?product), "(#|/|:){product}$"))
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Cost", product) 
    
    result = list(result)[0]
    return Cost(int(result.minCost), int(result.defaultCost), int(result.maxCost)) # type: ignore
    
def get_animal_cost(animal):
    query = f"""
        SELECT ?firstCost ?secondCost ?thirdCost
        WHERE {{
            ?animal :requiresMoneyToBuyAnimalFirst ?firstCost .
            ?animal :requiresMoneyToBuyAnimalSecond ?secondCost .
            ?animal :requiresMoneyToBuyAnimalThird ?thirdCost .
        FILTER(REGEX(STR(?animal), "(#|/|:){animal}$"))
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Animal cost", animal)
    
    result = list(result)[0]
    return AnimalCost(int(result.firstCost), int(result.secondCost), int(result.thirdCost)) # type: ignore

def get_shelter_cost(shelter):
    query = f"""
        SELECT ?cost
        WHERE {{
            ?shelter :requiresMoneyToBuy ?cost .
        FILTER(REGEX(STR(?shelter), "(#|/|:){shelter}$"))
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Shelter cost", shelter)
    
    result = list(result)[0] 
    return int(result.cost) # type: ignore

def get_animal_by_good(animal_good):
    query = f"""
        SELECT 
            (REPLACE(STR(?animal), "^.*#", "") as ?animal_name)
        WHERE {{
            ?animal_good :isProducedBy ?animal .
        FILTER(REGEX(STR(?animal_good), "(#|/|:){animal_good}"))
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Animal", animal_good)
    
    result = list(result)[0]
    return result.animal_name # type: ignore

def get_good_by_animal(animal):
    query = f"""
        SELECT 
            (REPLACE(STR(?animal_good), "^.*#", "") as ?animal_good_name)
        WHERE {{
            ?animal_good :isProducedBy ?animal .
            ?animal_good :isProducedBy ?animal .
        FILTER(REGEX(STR(?animal_good), "(#|/|:)Milk"))
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Animal product", animal)
    
    result = list(result)[0]
    return result.animal_good_name # type: ignore
    
def get_shelter_by_animal(animal):
    query = f"""
        SELECT 
            (REPLACE(STR(?animalShelter), "^.*#", "") as ?animal_shelter_name)
        WHERE {{
            ?animal :livesIn ?animalShelter
        FILTER(REGEX(STR(?animal), "(#|/|:){animal}"))
        }}
    """
    
    result = g.query(prefix + query)
    
    if len(result) == 0:
        raise BlankQueryResponseException("Animal shelter", animal)
    
    result = list(result)[0]
    return result.animal_shelter_name # type: ignore
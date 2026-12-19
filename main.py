import query
import recipe
from thefuzz import fuzz

def main():
    filename = "./recipes.txt"

    # query.delete_recipes()
    # query.insert_from_data(filename)
    ingredients = query.get_recipes_ingredients()

    for ingredient in ingredients:
      print(ingredient)    

    my_ing = ["Chicken", "Onions"]
    print(recipe.search_for_recipes(my_ing, ingredients, 1))

if __name__ == "__main__":
    main()

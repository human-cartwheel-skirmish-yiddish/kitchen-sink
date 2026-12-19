from thefuzz import fuzz

class Recipe:
  __slots__ = ["category", "name", "ingredients", "ingredientsStr", "steps"]

  def __init__(self, category, name, ingredients, steps):
    self.category = category
    self.name = name 
    self.ingredients = ingredients 
    self.ingredientsStr = []
    for anIngredient in ingredients:
      self.ingredientsStr.append(anIngredient.name)

    self.steps = steps

def parse_recipes(filename):
  recipes = []
  with open(filename) as f:
    for line in f:
      items = line.split(";");
      recipes.append(
        {
          "category": items[0],
          "name": items[1], 
          "ingredients": items[2].split("|"),
          "steps": items[3].split("|")}
      )

  return recipes
  
def search_for_recipes(query_ingredients_list, ingredients_from_recipes, min_match_qty):
  matched_recipe_ids = []

  # For each recipe's ingredients
  for ingredient_entry in ingredients_from_recipes:
    matched_cnt = 0
    recipe_id = ingredient_entry[0]
    ingredient_list = ingredient_entry[1]

    recipe_found = False

    # Pair-wise fuzzy match each string (I'm sorry....)
    for ingredient in ingredient_list:
      if recipe_found:
        break
      for query_ingredient in query_ingredients_list:
      # If match, increment match found
        matched_cnt += _isSimilarIng(query_ingredient, ingredient)
        if (matched_cnt == min_match_qty):
          matched_recipe_ids.append(recipe_id)
          recipe_found = True
          break
  
  return matched_recipe_ids


def _isSimilarIng(first, second):
  # return (((first.find(second)) != -1) or ((second.find(first)) != -1)) or ((fuzz.ratio(first, second)) > 50)
  return ((fuzz.ratio(first, second)) > 50)
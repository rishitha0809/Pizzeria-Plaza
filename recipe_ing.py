import pandas as pd
from save_to_csv import save_csv

# ----- 1) Recipe definitions -----
ingredients = {

    'margherita' : {'cheese' : 4 , 'herbs' : 1, 'dough' : 3},
    'chicken' : {'cheese' : 4 , 'herbs' : 1, 'dough' : 3, 'chicken' : 2},
    'hawaiian' : {'cheese' : 4 , 'herbs' : 1, 'dough' : 3, 'pineapple' : 2},
    'farm fresh' : {'cheese' : 4 , 'herbs' : 1, 'dough' : 3, 'veggies' : 2},
    'peri peri chilli' : {'cheese' : 4 , 'herbs' : 1, 'dough' : 3, 'spices' : 1, 'chillies' : 2},
    'garlic bread' : {'dough' : 2, 'garlic' : 1, 'butter': 1},
    'chicken wings': {'chicken' : 5, 'sauces' : 2, 'spices' : 1, 'herbs' : 1},
    'cheese balls' : {'cheese' : 3, 'dough' : 2}
}

# ----- 2) Ingredient details -----
details = {
    'ING001': ['spices', 0.15, 2],
    'ING002': ['herbs', 0.10, 2],
    'ING003': ['dough', 0.35, 80],
    'ING004': ['veggies', 1.00, 80],
    'ING005': ['garlic', 0.25, 10],
    'ING006': ['butter', 0.40, 20],
    'ING007': ['chicken', 0.9, 80],
    'ING008': ['chicken', 0.50, 50],
    'ING009': ['cheese', 0.25, 30],
    'ING0010': ['chillies', 0.50, 10],
    'ING0011': ['pineapple', 0.75, 20],
}

details_list = [[key, *value] for key, value in details.items()]
columns = ['ing_id', 'ing_name', 'ing_price', 'ing_weight']
ingredients_df = pd.DataFrame(details_list, columns=columns)
ingredients_df['ing_name_norm'] = ingredients_df['ing_name'].str.lower().str.strip()

# ----- 3) Load menu items to get item_id -----
menu_df = pd.read_csv('csv_files/menu_items.csv')
menu_df['item_name_norm'] = menu_df['item_name'].str.lower().str.strip()
itemname_to_id = dict(zip(menu_df['item_name_norm'], menu_df['item_id']))

# ----- 4) Build recipe rows -----
rows = []
missing_items = []
missing_ingredients = set()

recipe_id_start = 1200  # starting recipe_id

for i, (recipe_name, ing_data) in enumerate(ingredients.items()):
    recipe_id = recipe_id_start + i
    name_norm = recipe_name.lower().strip()

    if name_norm not in itemname_to_id:
        missing_items.append(recipe_name)
        continue

    item_id = itemname_to_id[name_norm]

    for ing_name, qty in ing_data.items():
        ing_norm = ing_name.lower().strip()
        match = ingredients_df[ingredients_df['ing_name_norm'] == ing_norm]

        if match.empty:
            missing_ingredients.add(ing_name)
            continue

        ing_id = match.iloc[0]['ing_id']

        rows.append({
            'item_id': item_id,
            'recipe_id': recipe_id,
            'recipe_name': recipe_name,
            'ing_id': ing_id,
            'qty': qty
        })

# ----- 5) Final DataFrame -----
recipe_df = pd.DataFrame(rows, columns=[
    'item_id', 'recipe_id', 'recipe_name', 'ing_id', 'qty'
])

# ----- 6) Save CSV -----
save_csv('recipe', recipe_df)

print("Saved recipe.csv with", len(recipe_df), "rows")
print(recipe_df.head(20))

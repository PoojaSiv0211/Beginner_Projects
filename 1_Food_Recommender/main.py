import pandas as pd

RECIPES = [
    ("Veg Fried Rice", {"rice","carrot","peas","soy sauce","spring onion","egg"}),
    ("Tomato Omelette", {"tomato","egg","onion","besan","chilli"}),
    ("Pasta Arrabbiata", {"pasta","tomato","garlic","chilli","olive oil"}),
    ("Paneer Wrap", {"paneer","tortilla","onion","capsicum","yogurt"}),
    ("Curd Rice", {"rice","yogurt","mustard","curry leaves"}),
    ("Lemon Rice", {"rice","lemon","mustard","peanuts","chilli"}),
]

def recommend(available_items, min_overlap=2, top_k=5):
    avail = {x.strip().lower() for x in available_items}
    scored = []
    for name, ing in RECIPES:
        score = len({i.lower() for i in ing} & avail)
        scored.append((name, score, ing))
    scored.sort(key=lambda t: t[1], reverse=True)
    return [(n, s, sorted(list(i))) for n, s, i in scored if s >= min_overlap][:top_k]

if __name__ == "__main__":
    pantry = ["rice","tomato","garlic","olive oil","yogurt","onion","chilli"]
    recs = recommend(pantry, min_overlap=2)
    df = pd.DataFrame(recs, columns=["recipe","overlap","ingredients"])
    print("\nAvailable items:", pantry)
    print("\nTop matches:\n")
    print(df.to_string(index=False))

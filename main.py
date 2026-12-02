import os

ENTRY = """Tuna-Mayo Lemon Crumb
1 pack 85 g, seasoning 3 g max
Broth: 400 ml water, 1 tbsp tuna oil, 2 garlic sliced, 1/2 tsp chilli, 1/2 lemon zest
Protein: 80 g tuna in oil
Veg: 60 g peas, 2 spring onions sliced
Egg: 1 large (50 g)
Top: 2 tbsp panko, 1 tbsp parmesan, 1 tsp capers chopped, 1 tbsp mayo, 1 tbsp lemon juice
1. Med pot: toast crumb 1 tsp oil 2 min golden; tip out
2. Med: bloom garlic, chilli, zest 2 tsp oil 1 min fragrant; add water, seasoning; boil
3. Simmer: egg in shell 6 min 30 sec jammy; cool 30 sec, peel, halve
4. High: noodles 2.5 min springy; peas last 1 min
5. Off heat: whisk mayo, lemon juice, 30 ml broth glossy; mash half tuna in, fold 30 sec; bowl, top tuna flakes, capers, onion, egg, crumb
Smoky: 80 g roast chicken for tuna; 1/2 tsp paprika in bloom
Sesame: 80 g tofu for tuna; crisp first 3 min, 1 tsp oil; 1 tsp sesame oil last
Tips: 1) 400 ml only; noodles 30 sec early; 2 tbsp broth saved loosens. 2) Crumb last: dry on wet. 3) Lemon off heat, warm bowl, eat in 5 min"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

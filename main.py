import os

ENTRY = """Tuna, Lemon & Caper Crumb
1 pack 85 g + seasoning.
Boost: 1 tbsp tuna oil, 2 sliced garlic cloves, 1/2 tsp chilli flakes, 1/2 lemon zest.
Protein: 80 g tuna in oil, drained. Veg: 60 g peas, 2 sliced spring onions. Egg: 1. Top: 2 tbsp panko, 1 tbsp parmesan, 1 tsp chopped capers, 1 tbsp lemon juice.
1. Medium: toast panko + parmesan in 1 tsp oil 2 min till golden; set aside.
2. Medium: bloom garlic, chilli, zest in other 2 tsp oil 1 min; add 400 ml water + seasoning; boil 1 min.
3. Simmer: egg 6.5 min; cool under tap 30 sec, peel, halve.
4. High: noodles 2.5 min, peas last 1 min. Off heat: fold in tuna, lemon, capers, spring onion 30 sec. Serve jammy egg + crumb; break yolk into broth.
Swaps: A) 80 g roast chicken for tuna + 1/2 tsp smoked paprika (2). B) 80 g tofu for tuna, crisped 3 min in 1 tsp oil + 1 tsp sesame oil, 1/2 tsp chilli crisp.
Tips: 1) 400 ml only, noodles 30 sec early: rich, springy. 2) Crumb last: crisp top, acid per bite. 3) Lemon off heat, eat now: bright, not soggy."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

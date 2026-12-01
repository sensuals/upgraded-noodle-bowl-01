import os

ENTRY = """Tuna-Caper Lemon Crumb
Base: 1x85g instant noodles + seasoning pack. One pot+bowl.
Broth: 400ml water, 1tbsp tuna oil, 2 garlic cloves sliced, 1tsp fish sauce, 1/2tsp chilli flakes, zest 1/2 lemon.
Protein 80g tuna in oil, drained. Veg 60g peas, 2 spring onions sliced. Egg 1 beaten. Top: 2tbsp panko, 1tbsp parmesan, 1tsp capers, 1tbsp lemon juice.
1. Medium heat: toast panko+parmesan in 1tsp tuna oil 2min; set aside.
2. Medium heat: warm 2tsp oil+garlic+chilli+zest 1min; add water, fish sauce, seasoning; boil 1min.
3. High heat: noodles 2min30s, add peas 30s.
4. Low heat: drizzle egg for ribbons, stir 30s; fold tuna 30s.
5. Off heat 30s: add lemon juice, capers, spring onion; add crumb.
Taste: tuna umami, lemon-caper acid, heat, rich oil; pack leads.
Var A: 80g rotisserie chicken +1/2tsp smoked paprika.
Var B: 80g tofu +1tsp sesame oil +chilli.
Tips: 1) Pull noodles 30s early; broth finishes them in bowl. 2) Crumb last, crisp. 3) Lemon off heat, serve now; sitting softens noodles."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

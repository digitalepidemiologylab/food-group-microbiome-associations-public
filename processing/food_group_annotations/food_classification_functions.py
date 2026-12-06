from openai import OpenAI
from dotenv import load_dotenv
import os
import json
import time
import concurrent.futures
from collections import Counter

load_dotenv(".env")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------- Prompt builders ----------


def _prompt_barcoded(
    product_name, product_categories, food_groups, ingredients_text=None
):
    return f"""Task: Assign the food product to exactly one category from the provided list.

Product:
- name: {product_name}
- categories (raw): {product_categories}
- food groups (raw): {food_groups}
- ingredients (optional): {ingredients_text if ingredients_text else "N/A"}

Allowed categories:
- Use exactly one value from the provided categories list, no variations.

Guidelines:
- Prefer the closest semantic match based on product name, categories, and groups.
- Ignore marketing terms, brand names, and health claims.
- If categories are very granular, map to the broader best-fit option in the allowed list.
- If multiple allowed categories could fit, choose the most specific one that still exists in the allowed list.
- Output only the final selection through the provided JSON schema, nothing else.
"""


def _prompt_regular(food_name):
    return f"""Task: Assign the food item to exactly one category from the provided list.

Food item:
- name: {food_name}

Allowed categories:
- Use exactly one value from the provided categories list, no variations.

Guidelines:
- Infer typical preparation and primary ingredients from the name.
- Ignore brand names and marketing language.
- If multiple allowed categories could fit, choose the most specific one that still exists in the allowed list.
- Output only the final selection through the provided JSON schema, nothing else.
"""


# ---------- Core LLM call with strict schema ----------


def _choose_category_strict(
    allowed_categories, prompt, model="gpt-5-nano", retries=3, timeout=None
):
    """
    Uses Chat Completions + structured outputs to return a single category
    guaranteed to be one of allowed_categories.
    """
    schema = {
        "type": "json_schema",
        "json_schema": {
            "name": "food_category_selection",
            "schema": {
                "type": "object",
                "properties": {
                    "category": {"type": "string", "enum": list(allowed_categories)}
                },
                "required": ["category"],
                "additionalProperties": False,
            },
            "strict": True,
        },
    }

    last_err = None
    for attempt in range(retries):
        try:
            # Chat Completions supports response_format directly
            resp = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You strictly select one category from the provided list.",
                    },
                    {"role": "user", "content": prompt},
                ],
                response_format=schema,
                timeout=timeout,
            )
            # Structured outputs return JSON as the message content
            raw = resp.choices[0].message.content
            out = json.loads(raw) if isinstance(raw, str) else raw
            cat = out.get("category")
            if cat in allowed_categories:
                return cat
            # Case-insensitive fallback
            norm_map = {c.lower(): c for c in allowed_categories}
            if isinstance(cat, str) and cat.lower() in norm_map:
                return norm_map[cat.lower()]
            raise ValueError(f"Invalid category returned: {cat}")
        except Exception as e:
            last_err = e
            time.sleep(min(2**attempt, 8))
    raise RuntimeError(f"Failed to classify after retries. Last error: {last_err}")


# ---------- Public functions ----------


def classify_barcoded_foods(
    off_df,
    food_categories,
    model="gpt-5-nano",
    n_runs=5,
    max_workers=16,
    timeout=None,
):
    """
    off_df must contain: barcode, product_name, categories, food_groups
    Returns dict keyed by barcode:
      {
        barcode: {
            "food_name": <str>,
            "runs": [cat1, cat2, ..., catN],
            "consensus": <mode or None>
        },
        ...
      }
    """
    # Prepare rows
    rows = off_df[
        ["barcode", "product_name", "categories", "food_groups", "ingredients_text"]
    ].dropna(subset=["barcode"])
    rows = rows.drop_duplicates(subset=["barcode"])

    def worker(row):
        bcode = row["barcode"]
        pname = row.get("product_name")
        pcats = row.get("categories")
        fgroups = row.get("food_groups")
        ingredients = row.get("ingredients_text")
        prompt = _prompt_barcoded(pname, pcats, fgroups, ingredients)
        runs = [
            _choose_category_strict(
                food_categories, prompt, model=model, timeout=timeout
            )
            for _ in range(n_runs)
        ]
        consensus = None
        try:
            counts = Counter(runs)
            top = counts.most_common()
            if top:
                # If tie, return the first category seen among the top ties
                max_count = top[0][1]
                consensus_candidates = [c for c, k in top if k == max_count]
                consensus = consensus_candidates[0]
        except Exception:
            pass
        return bcode, {"food_name": pname, "runs": runs, "consensus": consensus}

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as ex:
        futures = {ex.submit(worker, row): row["barcode"] for _, row in rows.iterrows()}
        for fut in concurrent.futures.as_completed(futures):
            bcode, payload = fut.result()
            results[bcode] = payload
    return results


def classify_regular_foods(
    unique_foods,
    food_categories,
    model="gpt-5-nano",
    n_runs=5,
    max_workers=16,
    timeout=None,
):
    """
    unique_foods is an iterable of food names.
    Returns dict keyed by food name:
      {
        food_name: {
            "runs": [cat1, cat2, ..., catN],
            "consensus": <mode or None>
        },
        ...
      }
    """
    names = list(unique_foods)

    def worker(food_name):
        prompt = _prompt_regular(food_name)
        runs = [
            _choose_category_strict(
                food_categories, prompt, model=model, timeout=timeout
            )
            for _ in range(n_runs)
        ]
        consensus = None
        try:
            counts = Counter(runs)
            top = counts.most_common()
            if top:
                max_count = top[0][1]
                consensus_candidates = [c for c, k in top if k == max_count]
                consensus = consensus_candidates[0]
        except Exception:
            pass
        return food_name, {"runs": runs, "consensus": consensus}

    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as ex:
        futures = {ex.submit(worker, nm): nm for nm in names}
        for fut in concurrent.futures.as_completed(futures):
            nm, payload = fut.result()
            results[nm] = payload
    return results

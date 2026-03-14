def generate_response(query, results):

    response = f"### You searched for: {query}\n\n"

    response += "### Recommended grocery items:\n"

    for _, row in results.iterrows():

        response += f"- {row['product']} (₹{row['price']})\n"

    if "breakfast" in query.lower():
        response += "\n### Suggested breakfast basket:\n"
        response += "- Oats\n- Milk\n- Fruits\n"

    if "dinner" in query.lower():
        response += "\n### Suggested dinner basket:\n"
        response += "- Rice\n- Vegetables\n- Cooking Oil\n"

    return response
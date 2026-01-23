import streamlit as st
import json

# Load data from JSON
def load_recipes():
    try:
        with open("recipes.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

# Save new recipe (optional future feature)
def save_recipes(data):
    with open("recipes.json", "w") as file:
        json.dump(data, file, indent=2)

# Display a single recipe
def show_recipe(name, data):
    st.subheader(name)
    st.markdown("### 🧂 Ingredients:")
    st.write(data[name]["ingredients"])
    st.markdown("### 📝 Steps:")
    st.write(data[name]["steps"])

# Streamlit app main function
def main():
    st.title("📖 Indian Recipe Book")
    st.markdown("Welcome to the Simple Indian Recipe Book 🍲")

    # Load recipes
    recipes = load_recipes()
    recipe_names = list(recipes.keys())

    st.markdown("### 👇 Choose a recipe to view:")

    selected_recipe = st.selectbox("Available Recipes:", recipe_names)

    if st.button("Show Recipe"):
        show_recipe(selected_recipe, recipes)

    st.markdown("---")

    # Optional: Display all recipe names
    with st.expander("📃 View All Recipe Names"):
        for i, name in enumerate(recipe_names, 1):
            st.write(f"{i}. {name}")

if __name__ == "__main__":
    main()
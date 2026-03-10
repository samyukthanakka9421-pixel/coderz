# StyleSense: Generative AI Powered Fashion Recommendation System
# Python Console Application

import random


class UserProfile:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender


class FashionRecommender:

    def __init__(self):
        self.trends = {
            "summer": ["Linen Shirts", "Cotton Dresses", "Light T-shirts"],
            "winter": ["Hoodies", "Wool Jackets", "Sweaters"],
            "rainy": ["Waterproof Jackets", "Quick-dry T-shirts", "Rain Boots"]
        }

        self.styles = {
            "casual": ["T-shirt with Jeans", "Hoodie with Joggers", "Shirt with Shorts"],
            "formal": ["Blazer with Trousers", "Suit with Tie", "Formal Shirt with Pants"],
            "party": ["Designer Dress", "Stylish Jacket with Denim", "Trendy Shirt with Boots"],
            "sport": ["Tracksuit", "Sports T-shirt with Shorts", "Gym Wear"]
        }

    def recommend(self, style, color, season, occasion):

        style = style.lower()
        season = season.lower()

        if style in self.styles:
            outfit = random.choice(self.styles[style])
        else:
            outfit = "Trendy Outfit"

        trend_item = random.choice(self.trends.get(season, ["Modern Fashion Wear"]))

        recommendation = f"""
Recommended Outfit
-------------------------
Style: {style}
Color Preference: {color}
Occasion: {occasion}
Season Trend: {trend_item}

Suggestion:
Try wearing a {color} {outfit}. 
This outfit matches the {season} fashion trends and is suitable for {occasion}.
"""

        return recommendation


def show_menu():
    print("\n========= StyleSense Menu =========")
    print("1. Get Fashion Recommendation")
    print("2. View Current Fashion Trends")
    print("3. Exit")
    print("===================================")


def show_trends(recommender):

    print("\nCurrent Fashion Trends:")
    for season, items in recommender.trends.items():
        print(f"\n{season.upper()} Trends:")
        for item in items:
            print("-", item)


def main():

    print("========================================")
    print("   StyleSense Fashion AI System")
    print("========================================")

    name = input("Enter your name: ")
    age = input("Enter your age: ")
    gender = input("Enter your gender: ")

    user = UserProfile(name, age, gender)

    recommender = FashionRecommender()

    while True:

        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":

            style = input("Enter preferred style (Casual/Formal/Party/Sport): ")
            color = input("Enter favorite color: ")
            season = input("Enter season (Summer/Winter/Rainy): ")
            occasion = input("Enter occasion (Office/College/Party/Gym): ")

            result = recommender.recommend(style, color, season, occasion)

            print("\nHello", user.name)
            print(result)

        elif choice == "2":
            show_trends(recommender)

        elif choice == "3":
            print("\nThank you for using StyleSense!")
            break

        else:
            print("Invalid option. Please try again.")


main()
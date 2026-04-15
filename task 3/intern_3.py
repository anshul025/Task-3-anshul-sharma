import pandas as pd

# load dataset
data = pd.read_csv("D:/movies_dataset.csv")

# show dataset
print("Movie Dataset:\n")
print(data)

# user preference
user_genre = input("\nEnter your preferred genre: ")

# matching logic
recommended = data[data["genre"].str.lower() == user_genre.lower()]

# recommendation output
if len(recommended) > 0:
    print("\nRecommended Movies for You:\n")
    print(recommended[["movie", "rating"]])
else:
    print("\nNo recommendations found for this genre.")
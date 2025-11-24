# movie_rating.py
# Ben Underwood

user_movie_rating = int(input("Please enter your movie rating (1-5 stars): "))
my_move_rating = 4
difference = abs(user_movie_rating - my_move_rating)
print("The difference between your rating and my rating is:", difference)

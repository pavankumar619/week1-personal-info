# P.Pavan Kumar. Project is all about building a program that stores and displays our personal information and we need to utilize variables,input/output and string formatting to achieve this
import string


name = "Pavan Kumar" # This variable stores the name of the person
age = 20 # This variable stores the age of the person
city = "Hyderabad"  # This variable stores the city where the person lives 
hobbies = ["Reading", "Traveling", "Cooking"]
favorite_food = input("Enter your favorite food: ") # This variable stores the favorite food of the person, and it takes input from the user
favorite_color = input("Enter your favorite color: ") # This variable stores the favorite color of the person, and it takes input from the user
#add basic validation to ensure that the user inputs are not empty
while not favorite_food:
    print("Favorite food cannot be empty. Please enter a valid input.")
    favorite_food = input("Enter your favorite food: ")

while not favorite_color:
    print("Favorite color cannot be empty. Please enter a valid input.")
    favorite_color = input("Enter your favorite color: ")
print("\nWelcome to the Personal Information Program! Here you can see all the details about me. Feel free to explore and learn more about me through this program.")
#create formatted output to display the personal information using fstrings and add seperators for better readability
print("=" * 40)
print("\nPersonal Information:\n")
print("=" * 40)
print(f"Name: {name}")  
print(f"Age: {age}")
print(f"City: {city}")      
print(f"Hobbies: {', '.join(hobbies)}")
print(f"Favorite Food: {favorite_food}")            
print(f"Favorite Color: {favorite_color}")



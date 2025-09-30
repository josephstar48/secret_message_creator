enter_message = f"{input("Enter your secret message: ")}"
  
display_name = f"{input("Enter the guest's name: ")}"

clean_message = enter_message.strip()
print(clean_message)

uppercase_message = clean_message.upper()
reversed_message = clean_message[::-1]

char_count = len(clean_message)
print(char_count)

message_combination = f"Hey {display_name}, here's your secret code: {reversed_message}"
print(message_combination)


menu = f"What would you like to see?"
print(menu)
option_one = f"1) Uppercase message"
print(option_one)
option_two = f"2) Reversed message"
print(option_two)
option_three = f"3) Number of Characters"
print(option_three)

user_choice = input("Enter the number of your choice: ")
if user_choice == "1":
    print(uppercase_message)
elif user_choice == "2":
    print(reversed_message)
elif user_choice == "3":
    print(char_count) 
else:
    print("Invalid choice. Please select 1, 2, or 3.")


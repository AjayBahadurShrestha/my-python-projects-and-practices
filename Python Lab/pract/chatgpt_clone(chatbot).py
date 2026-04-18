name='Lbef Chatbot'
print("=="*30)

print(f"Welcome to our ChatGpt clone (Chatbot) {name}")
print("=="*30)
print()
user=input("Enter Your Name: ")
print(f"Hello {user}, Welcome to our {name}")
print("Tell me How do I help You??")
print('**'*30)
print()
while True:
  message=input(f"{user}: ").lower()
  if 'your name' in message:
    print(f"{name}: Well !! My name is {name}")
  elif 'old are you ' in message:
    print(f"{name}: Well I can't tell my acutual age beacause I am created not born.")
  elif 'yourself' in message:
    print(f'''{name}: Well My name is {name}. I am simple chatbot created by one of the finest students of LBEF
              college Ajay Bahadur Shrestha. My main job is used to response about some queries which have already programmed.''')
  elif 'bye'in message or 'good bye' in message or 'thanks 'in message:
    print(f"""{name}: Thank you!! {user}, It was nice knowing you. Thanks for using our service""")
    break  
  else:
    print(f"{name}: Sorry!! I am not programmed to answer that question!!")




    
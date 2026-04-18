users = [{'name': 'Ajay', 'age': 15}, {'name': 'Bijaya', 'age': 20}]
l=list(filter(lambda u: u['age'] > 18, users)) 
print(l)
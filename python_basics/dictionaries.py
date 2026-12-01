personal_details = {
    "name": "John",
    "age": 12,
    "education_level": "graduate",
    "is_mature": True
}
# get value
# print(personal_details['name'])
# print(personal_details.get('age'))
# add Key/value
personal_details['phone'] = '0700000000'
# get Dict Keys
# print(personal_details.keys())
# get dict items
# print(personal_details.items())
# copy Dict
personal_details1 = personal_details.copy()
personal_details1['City'] = 'Kiambu'
# print(personal_details1)
# Remove item
del (personal_details1['age'])
personal_details1.pop('phone')
print(personal_details1)
# clear
personal_details1.clear()
print(personal_details1)
# getlenght
print(len(personal_details))
# list of dictionaries

people = [
    {'name': 'John', 'gender': 'male', 'height': 5.5},
    {'name': 'Esther', 'gender': 'female', 'height': 5.2}
]
print(people[1]['name'])

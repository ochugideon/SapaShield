vowels = {'a','e','i','u'}

name = 'lc'

#print(i [ for in vowels])
#     print('Bad')


# name2 = set(name)
# print(name2.union(vowels))
# if name2.intersection(vowels):
#     True
# else:
#     False

if (
    'a' not in name and
    'i' not in name and
    'e' not in name and
    'o' not in name and
    'u' not in name
):
    print('Bad')
     #and len(name) < 2:
else:
    print('Nice')
son = [1, 6, 78, 22, 5, 8]

# son.sort()
# print(son[len(son) - 2])

# son.sort()
# son.remove(son[len(son) - 1])
# print(son[len(son) - 1])

eng_katta = son[0]
ikkinchi = son[0]

for i in son:
    if i > eng_katta:
        ikkinchi = eng_katta
        eng_katta = i
    elif i > ikkinchi and i != eng_katta:
        ikkinchi = i

print(ikkinchi)

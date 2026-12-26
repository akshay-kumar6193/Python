list=[1,2,2,3,4,4,5,5,5,6]
cache = {}
for i in range(len(list)):
    if cache.get(list[i])==None:
        cache[list[i]]=1
    else:
        cache[list[i]]+=1

print(cache)


# for number in list:
#     if number in cache:
#         cache[number] += 1
#     else:
#         cache[number] = 1


# Kwargs

dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'d': 4, 'e': 5}
merged_dict = {**dict1, **dict2}
print(merged_dict)  # Output: {'a': 1, 'b':
from functools import reduce 

nums =[1,2,3,4,5,6]

print(nums)

evens = list(filter(lambda a : a%2 ==1 , nums))
print(evens)

sq = list(map(lambda a : a*a*a , evens))

print(sq)

db = reduce(lambda a , b : a-b , sq) 

print(db)



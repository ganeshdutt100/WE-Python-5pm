from functools import reduce
# def sum(*args , **kwargs):
#   print(args)
#   print(kwargs)


# sum(1,2,3 ,  name="xyz" , city="faridabad" )


# add = lambda a,b : a+b
# print(add(1,4))

num =  [12,34,56,78,90]

f =  list(filter(lambda x : x % 2  == 0 , num))
print(f) 
# b =  reduce(lambda a, b : a +b , num)
# print(b)
# for i in a:
#     print(i)

# v =  list(map(lambda x : x+2, a))
# print(v)
# sum = 0
# for i  in  a:
# 
#     sum = sum +i
# 
# print(sum)    
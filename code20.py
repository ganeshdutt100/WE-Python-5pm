from functools import reduce
# def sum(*args , **kwargs):
#   print(args)
#   print(kwargs)


# sum(1,2,3 ,  name="xyz" , city="faridabad" )


# add = lambda a,b : a+b
# print(add(1,4))

# num =  [1,2,3,4,5]
# squares =  [x * x for x in num]
# squares =  [x * x for x in num if x % 2 == 0 ]

# print(squares)
# [expression for  item in iterable if condition]

# f =  list(filter(lambda x : x % 2  == 0 , num))
# print(f) 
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


try:
    num  =  5
    result  =  num/4
except:
    print("error")

else:
    print("result :" , result )

finally:
    print('fin')    
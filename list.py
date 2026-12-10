#list creation
L1 = [1,2,3,4,5]
print(L1)

L2 = ["Hello",4.5,6+5j,5]
print(L2)

#2D
L3 = [1,2,3,[4,5]]
print(L3)

#3D
L4 = [[[1,2],[3,4]],[[5,6],[7,8]]]
print(L4)

#through type conversion
L5 = list("Hifza")
print(L5)

#accesssing the list
print(L1[0])
print(L1[-1])
print(L1[::-1])
print(L3[-1][0])
print(L4[-1][-1][0])

#editing
L1[0]=100
print(L1)
L1[-1]=500
print(L1)
L1[1:4]=[200,300,400]
print(L1)

#adding new items
#append
L1.append(600)
print(L1)

#extend
L1.extend([700,800,900])
print(L1)

#insert
L1.insert(1,1300)
print(L1)
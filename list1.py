# 1.print all the elements of the list 
n=[1,2,'rithika',4.5,True,3+5j]
print(n[0:])
# 2.Find the length of a list without using len().
n= [1, 2, 'rithika', 4.5, True, 3 + 5j]
length = 0
for x in n:
    length += 1
print("Length of the list is:", length)
 # 3.Find the sum of all elements.
n1=[1,2,3,4,5]
sum1=0
for x in n1:
    sum1=sum1+x
print("Sum of the list is:", sum1)
# 4.Find the maximum element.
n=[1,2,3,4,5]
max1=n[0]
for x in n:
    if x>max1:
        max1=x
print("Maximum element in the list is:", max1)
# 5.Find the minimum element.
n=[7,9,6,8,3,2]
min1=n[0]
for x in n:
    if x<min1:
        min1=x
print("Minimum element in the list is:", min1)
#6.Find the minimum element.
n=[1,2,3,4,5]
sum1=0
count=0
for x in n:
    sum1=sum1+x
    count+=1
average=sum1//count
print("Average of the list is:", average)
#7.Count even and odd numbers.
n=[1,2,3,4,5]
count=0
for x in n:
    if x%2==0:
        count+=1
print("Count of even numbers in the list is:", count)

if x%2==1:
        count+=1
print("Count of odd numbers in the list is:", count)
# 8.Print all positive numbers.
n=[1,2,-3,4,-5]
for x in n:
    if x>0:
     print(f"positive number: {x}")
print()  
# 9.Print all negative numbers.
n=[1,2,-3,4,-5]
for x in n:
    if x<0:
     print(f"negative number: {x}")
print()  
# 10.Count positive and negative numbers.
n = [1, 2, -3, 4, -5]
count_positive = 0
count_negative = 0

for x in n:
    if x > 0:
        count_positive += 1
    elif x < 0:
        count_negative += 1

print("Count of positive numbers in the list is:", count_positive)
print("Count of negative numbers in the list is:", count_negative)
# 11.Reverse a list without using reverse().
n=[1, 2, 3, 4, 5]
rev=[]
for x in n:
    rev=[x]+rev
print("Reverse of the list is:", rev)
# 12.Print elements at even indexes.
n=[1, 2, 3, 4, 5]
for x in range(len(n)):
    if x%2==0:
        print(f"Even index element: {n[x]}")
# 13.Print elements at odd indexes.
n=[1, 2, 3, 4, 5]
for x in range(len(n)):
    if x%2==1:
        print(f"Odd index element: {n[x]}")
# 14.Find the second largest element.
n=[67,90,34,67,27,56,98,45,23,12]
n.sort()
print("Second largest element in the list is:", n[-2])
# 15.Find the second smallest element.
n=[67,90,34,67,27,56,98,45,23,12]
n.sort()
print("Second smallest element in the list is:", n[1])


    

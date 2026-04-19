'''
#1.
def remove_duplicates(arr):
    result=[]
    for x in arr:
        if x not in result:
            result.append(x)
    return result
a=[8,2,1,2,2,2,2,33,33,3,4]
print(remove_duplicates(a))

#2.
def left_rotate_by_one(arr):
    print('Before Shifting',arr)
    if len(arr)==0:
        return arr
    return arr[1:]+[arr[0]]
a=[9,2,23,1,3,8]
print("After Shifting",left_rotate_by_one(a))

#3.
def left_rotate(arr,k):
    n=len(arr)
    k=k%n
    return arr[k:]+arr[:k]
a=[2,28,2,21,998,1]
print(left_rotate(a,3))

#4.
def is_sorted(arr):
    for i in range(len(arr)-1):
        if arr[i]>arr[i+1]:
            return False
    return True
a=[1,2,9,3,3,7]
print("Sorting Order Results in..",is_sorted(a))

#5.
def count_vowels(s):
    count=0
    for ch in s.lower():
        if ch in "aeiou":
            count+=1
    return count
a="jayasudha thiyagarajan"
print(count_vowels(a))

#6.
def count_even_odd(arr):
    even=[]
    odd=[]
    for x in arr:
        if x%2==0:
            even.append(x)
        else:
            odd.append(x)
    return even,odd
a=[2,4,5,7]
print(count_even_odd(a))

#7.
def unique_elements(arr1, arr2):
    result = []
    for x in arr1:
        if x not in arr2:
            result.append(x)
    for x in arr2:
        if x not in arr1:
            result.append(x)
    return result
arry1=[2,24,43,1,0]
arry2=[2,42,5,2,3]
print(unique_elements(arry1,arry2))

#8.
def find_min_max(arr):
    min_val = max_val = arr[0]
    for x in arr[1:]:
        if x < min_val:
            min_val = x
        elif x > max_val:
            max_val = x
    return min_val, max_val
a=[23,434,5,28,12,2,2,0,1,2,2]
print(find_min_max(a))

#9.
def intersection(arr1, arr2):
    result = []
    temp = arr2.copy()
    for x in arr1:
        if x in temp:
            result.append(x)
            temp.remove(x)
    return result
arry1=[5,2333,34,9]
arry2=[83,43,21,9]
print(intersection(arry1,arry2))

#10.
def find_min_max(arr):
    min_val = max_val = arr[0]
    for x in arr[1:]:
        if x < min_val:
            min_val = x
        elif x > max_val:
            max_val = x
    return min_val, max_val
arry=[]
n=int(input("ENTER YOUR TOTAL NO OF ELEMENTS: "))
for i in range(n):
    num=int(input("ENTER YOUR LIST ELEMENT VALUES: "))
    arry.append(num)
print(find_min_max(arry))

'''

























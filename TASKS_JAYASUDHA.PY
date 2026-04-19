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

#5.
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
'''

































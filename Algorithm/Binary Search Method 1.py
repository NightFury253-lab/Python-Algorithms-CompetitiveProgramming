x=int(input())
array=[1,5,3,2]
array.sort()
a,b=0,len(array)-1
found=-1

while a<=b:
    k=a+(b-a)//2
    if array[k]==x:
        found=k
        break
    if array[k]>x:
        b=k-1
    else:
        a=k+1
'''Midpoint (k = a + (b - a) // 2): Picks the
middle index using floor division (//) so k is an integer.'''

'''Match check (if array[k] == x:): Saves k into found and uses break to exit
the loop immediately instead of overwriting the match.'''    

'''If array[k] > x, x must lie to the left, so b moves to k - 1'''

'''Otherwise (array[k] < x), x must lie to the right, so a moves to k + 1.'''
print(found)

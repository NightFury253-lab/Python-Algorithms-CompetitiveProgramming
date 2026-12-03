#kadane's algorithm
'''Suppose array = [-2, 5, -1, 4], starting with best = 0 and total = 0:
1. k = 0 (array[0] = -2): max(-2, 0 + (-2)) -> total = -2 (extending gives -2, starting gives -2).
2. k = 1 (array[1] = 5): max(5, -2 + 5) -> total = 5. Extending gives 3, while starting fresh at 5 is larger, so the subarray resets to index 1.
3. k = 2 (array[2] = -1): max(-1, 5 + (-1)) -> total = 4. Extending (4) beats starting fresh (-1), so it keeps the subarray [5, -1].
4. k = 3 (array[3] = 4): max(4, 4 + 4) -> total = 8. Extending (8) beats starting fresh (4), giving subarray [5, -1, 4] with sum 8.
'''
#without changing order
n=[-1,2,4,-3,5,2,-5,2]
tot=0
best=0
for k in range(len(n)):
    tot=max(n[k],tot+n[k])
    best=max(best,tot)
print(best)

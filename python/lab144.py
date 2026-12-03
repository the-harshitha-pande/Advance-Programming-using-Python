arr=[2,4,6,8,10]
k=3
max_sum=float('-inf')
for i in range(len(arr) - k + 1):
    current_sum=0
    for j in range(i,i+k):
        current_sum += arr[j]
    max_sum=max(max_sum,current_sum)
print("maximum sum:",max_sum)

arr=[2,4,6,8,10]
k=3
w_sum=sum(arr[:k])
max_sum=w_sum
start_index=0
for i in range(k,len(arr)):
    w_sum = w_sum-arr[i-k]+arr[i]
    if w_sum>max_sum:
        max_sum=w_sum
        start_index=i-k+1
max_subarray=arr[start_index:start_index+k]
print("max sum:",max_sum)
print("elements contributing to maximum sum :",max_subarray)
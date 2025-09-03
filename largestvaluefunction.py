def largest(arr,n):
    max=arr[0]
    for i in range(1,n):
        if arr[i]>max:
            max=arr[i]
    return max
arr=[10,324,45,90,980]
n=len(arr)
ans=largest(arr,n)
print("Largest Value is ",ans)

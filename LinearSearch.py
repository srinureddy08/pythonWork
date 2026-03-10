arr = [10, 25, 30, 45, 50]
key = 45

for i in range(len(arr)):
    if arr[i] == key:
        print("Element found at position", i)
        break
else:
    print("Element not found")

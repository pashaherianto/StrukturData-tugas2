def irisan_urut(arr1, arr2):
    
    set2 = set(arr2)
    hasil = []
    for item in arr1:
        if item in set2 and item not in hasil:
            hasil.append(item)
    return hasil


if __name__ == "__main__":
    # contoh penggunaan
    a = [1, 2, 2, 3]
    b = [2, 3, 4]
    print(irisan_urut(a, b))  # Output: [2, 3]
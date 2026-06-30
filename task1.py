def find_min_max(arr):
    if not arr:
        raise ValueError("Array must not be empty")

    if len(arr) == 1:
        return arr[0], arr[0]

    if len(arr) == 2:
        return (arr[0], arr[1]) if arr[0] < arr[1] else (arr[1], arr[0])

    mid = len(arr) // 2

    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    return min(left_min, right_min), max(left_max, right_max)


if __name__ == "__main__":
    numbers = [7, 2, 15, 4, 10, -5, 20, 1]

    minimum, maximum = find_min_max(numbers)

    print("Масив:", numbers)
    print("Мінімум:", minimum)
    print("Максимум:", maximum)
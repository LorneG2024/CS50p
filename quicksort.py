def qs(arr,lo,hi):
    if lo >= hi:
        return
    pivot_idx = partition(arr,lo,hi)
    qs(arr, lo, pivot_idx -1)
    qs(arr, pivot_idx + 1, hi)

def partition(arr, lo, hi):
    pivot = arr[hi]
    idx = lo - 1
    _ = lo
    while _ < hi:
        if arr[_] <= pivot:
            idx += 1
            tmp = arr[_]
            arr[_] = arr[idx]
            arr[idx] = tmp
        _ += 1

    idx += 1
    arr[hi], arr[idx] = arr[idx], pivot

    return idx


def main():
    arr = [6,5,1,88,91,55,8,15,3,66,27]
    print(arr, "before sort")
    qs(arr, 0, len(arr) - 1)
    print(arr, "after sort")

if __name__ == "__main__":
    main()

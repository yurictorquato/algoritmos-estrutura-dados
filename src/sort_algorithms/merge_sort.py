# from array import array
from collections.abc import MutableSequence


def main() -> None:
    from array import array

    # numbers = [20, 35, -15, 7, 55, 1, -22]
    numbers = array("i", [20, 35, -15, 7, 55, 1, -22])

    print(f"Sorting: {numbers}")
    merge_sort(numbers)
    print(f"The sorted data is: {numbers}")


def merge(data: MutableSequence, start: int, mid: int, end: int) -> None:
    """Merge the left and right values around the ``mid``point of ``data``."""

    if data[mid - 1] <= data[mid]:
        return

    left_pos = start
    right_pos = mid
    temp_index = 0

    temp = list([0] * (end - start))
    # temp = array(data.typecode, [0] * (end - start))

    while (left_pos < mid) and (right_pos < end):
        if data[left_pos] <= data[right_pos]:
            temp[temp_index] = data[left_pos]
            left_pos += 1
        else:
            temp[temp_index] = data[right_pos]
            right_pos += 1

        temp_index += 1

    length = mid - left_pos
    # data[start + temp_index : start + temp_index + lenght] = data[left_pos:mid]
    for i in range(length):
        data[start + temp_index + i] = data[left_pos + i]
    # data[start : start + temp_index] = temp[0:temp_index]
    for i in range(temp_index):
        data[start + i] = temp[i]


def merge_sort(data: MutableSequence, start: int = 0, end: int | None = None) -> None:
    """Sorts a mutable sequence (eg. list or array) in place."""

    # The function can be called with only the data.
    if end is None:
        end = len(data)

    if (end - start) < 2:
        return

    # {20, 35, -15, 7, 55, 1, -22}

    mid = (start + end) // 2

    merge_sort(data, start, mid)
    merge_sort(data, mid, end)
    merge(data, start, mid, end)


if __name__ == "__main__":
    main()

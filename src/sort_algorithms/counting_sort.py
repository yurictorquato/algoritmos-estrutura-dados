from collections.abc import MutableSequence


def main() -> None:
    from array import array

    numbers = array("Q", [2, 5, 9, 8, 2, 8, 7, 10, 4, 3])

    print(f"Sorting: {numbers}")
    counting_sort(numbers, min(numbers), max(numbers))
    print(f"The array is sorted: {numbers}")


def counting_sort(data: MutableSequence[int], min_value: int, max_value: int) -> None:
    """Sorts a mutable sequence (e.g. list or array) of integers in place.

    :param data: The sequence (list, array, etc.) to be sorted.
    :param min_value: The smallest value in ``data`` (can be negative).
    :param max_value: The largest value in ``data`` (can also be negative, but greater than minimum).
    :return: Nothing is returned, the input ``data`` sequence will be modified by this function."""
    count_array = [0] * (max_value - min_value + 1)

    for val in data:
        count_array[val - min_value] += 1

    data_index = 0
    for index, count in enumerate(count_array):
        for _ in range(count):  # We loop `count` times.
            data[data_index] = index + min_value
            data_index += 1


if __name__ == "__main__":
    main()

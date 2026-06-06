from collections.abc import Callable, MutableSequence
from itertools import accumulate
from typing import Literal


def main() -> None:
    numbers = [20, -140, 35, -150, -148, 7, 55, 1, -202]

    print(f"Sorting: {numbers}")
    radix_sort(numbers, 10, 3)
    print(f"The sorting data is: {numbers}")


def radix_sort(data: MutableSequence[int], radix: int, width: int) -> None:
    """Radix Sort - sort a ``MutableSequence`` of integers."""

    def get_digit(val: int, pos: int, r: int) -> int:
        """"""

        return (val // r**pos) % r

    def get_sign(val: int, *_) -> Literal[0, 1]:
        return 0 if val < 0 else 1

    def radix_counting_sort(
        values: MutableSequence[int], position: int, rad: int, key: Callable
    ) -> None:
        """"""

        num_items = len(values)
        count_array = [0] * rad

        for value in values:
            count_array[key(value, position, rad)] += 1

        # Calculate a prefix sum over count_array
        count_array[:] = accumulate(count_array)

        output = [0] * num_items
        for value in reversed(values):
            count_index = key(value, position, rad)
            count_array[count_index] -= 1
            output[count_array[count_index]] = value

        # Transfer the sorted values back into the original list
        for index, value in enumerate(output):
            values[index] = value

    # Call radix_counting_sort to sort by each digit
    for p in range(width):
        radix_counting_sort(data, p, radix, get_digit)

    # Now a final sort based on the sign
    radix_counting_sort(data, 0, 2, get_sign)


if __name__ == "__main__":
    # from array import array

    main()

from collections.abc import MutableSequence
from itertools import accumulate


def main() -> None:
    numbers = array("Q", [1330, 8792, 1594, 4725, 4586, 5729])

    print(f"Sorting: {numbers}")
    radix_sort(numbers, 10, 4)
    print(f"The sorting data is: {numbers}")


def radix_sort(data: MutableSequence[int], radix: int, width: int) -> None:
    """Radix sort - sort a ``Mutable Sequence`` of positive integers."""

    def get_digit(val: int, pos: int, r: int) -> int:
        """Fetch a digit from position ``pos`` in ``val`` considering radix ``r``."""

        return (val // r**pos) % r

    def radix_counting_sort(
        values: MutableSequence[int], position: int, rad: int
    ) -> None:
        """Sort integer values using a stable counting sort."""

        num_items = len(values)
        count_array = [0] * rad

        for value in values:
            count_array[get_digit(value, position, rad)] += 1

        # Calculate a prefix sum over count_array.
        count_array[:] = accumulate(count_array)

        output = [0] * num_items
        for value in reversed(values):
            count_index = get_digit(value, position, rad)
            count_array[count_index] -= 1
            output[count_array[count_index]] = value

        # Transfer the sorted values back into the original list.
        for index, value in enumerate(output):
            values[index] = value

    # Call radix_counting_sort to sort by each digit.
    for p in range(width):
        radix_counting_sort(data, p, radix)


if __name__ == "__main__":
    from array import array

    main()

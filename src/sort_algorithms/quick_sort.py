from collections.abc import MutableSequence


def main() -> None:
    from array import array

    # numbers = [20, 35, -15, 7, 55, 1, -22]
    numbers = array("i", [20, 35, -15, 7, 55, 1, -22])

    print(f"Sorting: {numbers}")
    quick_sort(numbers)
    print(f"The sorted data is: {numbers}")


def quick_sort(data: MutableSequence) -> None:
    """Sorts a mutable sequence (eg. list or array) in place.

    This is the entry point for _quicksort."""

    _quick_sort(data, start=0, end=len(data) - 1)


def _quick_sort(data: MutableSequence, start: int, end: int) -> None:
    """Sorts a mutable sequence (eg. list or array) in place."""

    if start < end:
        # The merge steps.
        mid = start + (end - start) // 2
        pivot = data[mid]
        i, j = start, end

        while i < j:
            # Move the left index to the right while the element at the left index is less than the pivot.
            while data[i] < pivot:
                i += 1

            # Move the fight index to the left while the element at the right index is greater than pivot.
            while data[j] > pivot:
                j -= 1

            if i <= j:
                if i != j:  # not necessary to swap if i == j.
                    data[i], data[j] = data[j], data[i]
                i += 1
                j -= 1

        # Recursively process the left and right sub-arrays.
        _quick_sort(data, start, j)
        _quick_sort(data, i, end)


if __name__ == "__main__":
    main()

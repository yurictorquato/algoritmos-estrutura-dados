from collections.abc import Callable, MutableSequence
from itertools import accumulate


def main() -> None:
    from src.sort_algorithms.basic_employee import BasicEmployee

    def employee_key(emp: BasicEmployee) -> int:
        return emp.id

    employee_details = (
        ("Mary", "Amis", 4725),
        ("Mike", "Blogs", 4586),
        ("John", "Charles", 1330),
        ("John", "Doe", 8792),
        ("Jane", "Evans", 1594),
        ("Adele", "Freeman", 5729),
    )  # Employees arranged by the last name then first name.

    # Build the list that we're going to sort.
    employee_list = [BasicEmployee(*detail) for detail in employee_details]

    print(f"{len(employee_list)=}")

    max_value = max(emp.id for emp in employee_list)

    stable_counting_sort(employee_list, max_value, key=employee_key)
    for employee in employee_list:
        print(employee)


def stable_counting_sort(
    data: MutableSequence, max_value: int, key: Callable | None = None
) -> None:
    """Stable counting sort to sort a list in place.

    :param data: The list to sort.
    :param max_value: The maximum value in the list.
    :param key: A function that will be applied to each item, to get the value to sort on.
    :return: None, the data list is modified to contain its items in sorted order."""

    count_array: list[int] = [0] * (max_value + 1)
    output: list = [0] * len(data)

    for item in data:
        if key:
            count_index = key(item)
        else:
            count_index = item
        count_array[count_index] += 1

    # Calculate a prefix sum over count_array
    # for i in range(1, len(count_array)):
    #     count_array[i] += count_array[i - 1]

    count_array[:] = accumulate(count_array)

    # for item in data: # is not stable
    for item in reversed(data):
        if key:
            count_index = key(item)
        else:
            count_index = item
        count_array[count_index] -= 1
        output[count_array[count_index]] = item

    # Transfer the sorted values back into the original list.
    # data[:] = output[:]

    for index, item in enumerate(output):
        data[index] = item


if __name__ == "__main__":
    main()

from lists.employee import Employee
from doubly_linked_list import DoublyLinkedList


def main() -> None:
    jane = Employee("Jane", "Jones")
    john = Employee("John", "Doe")
    mary = Employee("Mary", "Smith")
    mike = Employee("Mike", "Wilson")

    employee_list = DoublyLinkedList()

    employee_list.add(mike)
    employee_list.add(mary)
    employee_list.add(john)
    employee_list.add(jane)

    # current = employee_list.head
    # while current is not None:
    #     print(current.value)
    #     current = current.next_node

    for employee in employee_list:
        print(employee)

    print("*" * 80)

    print(employee_list.pop())
    print(employee_list.pop())
    print(employee_list.pop())
    print(employee_list.pop())

    print("*" * 80)

    # current = employee_list.tail
    # while current is not None:
    #     print(current.value)
    #     current = current.previous_node

    for employee in reversed(employee_list):
        print(employee)


if __name__ == "__main__":
    main()

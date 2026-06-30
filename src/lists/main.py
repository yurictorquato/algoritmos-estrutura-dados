from employee import Employee
from linked_list import LinkedList


def main() -> None:
    jane = Employee("Jane", "Jones")
    john = Employee("John", "Doe")
    mary = Employee("Mary", "Smith")
    mike = Employee("Mike", "Wilson")

    employee_list = LinkedList()

    employee_list.add(mike)
    employee_list.add(mary)
    employee_list.add(john)
    employee_list.add(jane)

    # print(employee_list)
    #
    # bill = Employee("Bill", "Brag")
    # employee_list.add(bill)
    #
    # removed = employee_list.delete()
    # print(removed == bill)

    # current_node = employee_list.head
    # while current_node is not None:
    #     print(current_node.value)
    #     current_node = current_node.next_node

    for node in employee_list:
        print(node)


if __name__ == "__main__":
    main()

import locale
from operator import attrgetter, itemgetter

from src.sort_algorithms.example_data import BasicEmployee, employee_list, planets, vehicles, vikings


def main() -> None:
    ordered = sorted(planets, key=planet_sort)
    print(f"{planets=}")
    print(f"{ordered=}")

    planets.sort(reverse=True)  # Sort in place (and returns None)
    print(f"{planets=}")

    employee_list.sort(key=attrgetter("last_name", "first_name"))
    for emp in employee_list:
        print(emp)

    sorted_vehicles = sorted(vehicles, key=itemgetter("model"))
    for vehicle in sorted_vehicles:
        print(vehicle)

    print(vikings)
    vikings.sort()
    print(vikings)

    # Set the locale to Norwegian
    # locale.setlocale(locale.LC_ALL, locale="no_NO.UTF-8")

    # # Sort the list using the Norwegian locale
    # vikings.sort(key=locale.strxfrm)
    # print(vikings)

    employee_list.sort()
    for emp in employee_list:
        print(emp)


def employee_key(employee: BasicEmployee) -> str:
    return employee.last_name


def planet_sort(planet: str) -> str:
    return planet[-1]


if __name__ == "__main__":
    main()

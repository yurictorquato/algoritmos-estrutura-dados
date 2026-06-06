from dataclasses import dataclass, field
from typing import ClassVar


@dataclass(order=True)
class Employee:
    """Class storing (very) basic employee details."""

    next_id: ClassVar = 0
    id: int = field(init=False)
    first_name: str
    last_name: str

    def __post_init__(self):
        Employee.next_id += 1
        self.id = Employee.next_id


class ManualEmployee:
    """Class storing (very) basic employee details without dataclass decorator."""

    next_id = 0

    def __init__(self, first_name: str, last_name: str) -> None:
        ManualEmployee.next_id += 1

        self.id = ManualEmployee.next_id
        self.first_name = first_name
        self.last_name = last_name

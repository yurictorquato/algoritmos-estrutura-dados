from vehicles import drive_protocol, drive_manual


class Van:
    def __init__(self, name: str) -> None:
        self.name = name
        self.running = False

    def start(self) -> None:
        self.running = True
        print(f"{self.name} engine started.")

    def go(self) -> None:
        if self.running:
            print(f"{self.name} accelerating to 30 mph.")
            return
        print(f"{self.name} doesn't move.")

    def steer(self, direction: str) -> None:
        print(f"{self.name} turning {direction}.")

    def stop(self) -> None:
        print(f"{self.name} stops safely.")


class Car:
    def __init__(self, name: str) -> None:
        self.name = name
        self.running = False

    def start(self) -> None:
        self.running = True
        print(f"{self.name} engine started.")

    def go(self) -> None:
        if self.running:
            print(f"{self.name} accelerating to 30 mph.")
            return
        print(f"{self.name} doesn't move.")

    def steer(self, direction: str) -> None:
        print(f"{self.name} turning {direction}.")

    def stop(self) -> None:
        print(f"{self.name} stops safely.")

    def change_gear(self, gear: int):
        print(f"{self.name} is now in another gear.")


def main() -> None:
    ford = Van("Ford transit van")
    drive_protocol(ford)

    print()

    dodge = Car("1969 Charger")
    drive_manual(dodge)


if __name__ == "__main__":
    main()

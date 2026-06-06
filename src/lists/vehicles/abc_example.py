from vehicles import drive, Vehicle


class Van(Vehicle):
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


def main() -> None:
    ford = Van("Ford transit van")
    drive(ford)


if __name__ == "__main__":
    main()

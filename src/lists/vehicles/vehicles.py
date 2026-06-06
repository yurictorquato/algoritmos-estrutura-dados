from abc import ABC, abstractmethod
from typing import Protocol


class Vehicle(ABC):
    @abstractmethod
    def start(self):
        """Start the vehicle."""

    @abstractmethod
    def go(self):
        """Drive away."""

    @abstractmethod
    def steer(self, direction):
        """Turn in the specified direction."""

    @abstractmethod
    def stop(self):
        """Apply the brakes."""

    @abstractmethod
    def change_gear(self, gear: int):
        """Change to another gear."""


class Driveble(Protocol):
    def start(self):
        """Start the vehicle."""

    def go(self):
        """Drive away."""

    def steer(self, direction):
        """Turn in the specified direction."""

    def stop(self):
        """Apply the brakes."""


class Geared(Protocol):
    def change_gear(self, gear: int):
        """Change to another gear."""


class ManualTransmission(Driveble, Geared, Protocol):
    """A vehicle with a manual transmission."""


def drive(vehicle):
    vehicle.go()
    vehicle.start()
    vehicle.go()
    vehicle.steer("right")
    vehicle.stop()


def drive_protocol(vehicle: Driveble):
    vehicle.go()
    vehicle.start()
    vehicle.go()
    vehicle.steer("right")
    vehicle.stop()


def drive_manual(vehicle: ManualTransmission):
    vehicle.start()
    vehicle.change_gear(1)
    vehicle.go()
    vehicle.steer("right")
    vehicle.stop()

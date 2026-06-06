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


class Driveble(Protocol):
    def start(self):
        """Start the vehicle."""

    def go(self):
        """Drive away."""

    def steer(self, direction):
        """Turn in the specified direction."""

    def stop(self):
        """Apply the brakes."""


def drive(vehicle):
    vehicle.go()
    vehicle.start()
    vehicle.go()
    vehicle.steer("right")
    vehicle.stop()


def drive_protocol(vehicle):
    vehicle.go()
    vehicle.start()
    vehicle.go()
    vehicle.steer("right")
    vehicle.stop()

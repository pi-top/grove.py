
try:
    from grove.gpio.gpio_rpi import GPIO
except ImportError as e:
    raise ImportError('RPi.GPIO is not available.') from e

from grove.gpio.wrapper import GPIOWrapper

__all__ = ['GPIO', 'GPIOWrapper']

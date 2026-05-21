import math


class GeometricObject:
    '''
    A class representing a geometric object.
    '''
    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        color: str = 'black',
        filled: bool = False
    ) -> None:
        '''
        Initialize a GeometricObject instance.

        Args:
            x (float): X-coordinate. Defaults to 0.0.
            y (float): Y-coordinate. Defaults to 0.0.
            color (str): Object color. Defaults to 'black'.
            filled (bool): Fill state. Defaults to False.
        '''
        self.__x = float(x)
        self.__y = float(y)
        self.color = str(color)
        self.filled = bool(filled)

    def set_coordinate(self, x: float, y: float) -> None:
        '''
        Set new coordinates for the object.

        Args:
            x (float): New X-coordinate.
            y (float): New Y-coordinate.
        '''
        self.__x = float(x)
        self.__y = float(y)

    def set_color(self, color: str) -> None:
        '''
        Set the color of the object.

        Args:
            color (str): New color value.
        '''
        self.color = str(color)

    def set_filled(self, filled: bool) -> None:
        '''
        Set the fill state of the object.

        Args:
            filled (bool): Fill state.
        '''
        self.filled = filled

    def get_x(self) -> float:
        '''
        Get the X-coordinate.

        Returns:
            float: The X-coordinate.
        '''
        return self.__x

    def get_y(self) -> float:
        '''
        Get the Y-coordinate.

        Returns:
            float: The Y-coordinate.
        '''
        return self.__y

    def get_color(self) -> str:
        '''
        Get the color of the object.

        Returns:
            str: The color value.
        '''
        return self.color

    def is_filled(self) -> bool:
        '''
        Check whether the object is filled.

        Returns:
            bool: True if filled, otherwise False.
        '''
        return self.filled

    def __str__(self) -> str:
        '''
        Return a human-readable string representation of the object.

        Returns:
            str: Detailed object description.
        '''
        return (f'({self.__x}, {self.__y})\n'
                f'color: {self.color}\nfilled: {self.filled}')

    def __repr__(self) -> str:
        '''
        Return a concise representation of the object.

        Returns:
            str: Short formatted object description.
        '''
        fill_str = 'filled' if self.filled else 'no filled'
        return f'({int(self.__x)}, {int(self.__y)}) {self.color} {fill_str}'


class Circle(GeometricObject):
    '''
    A class representing a circle.
    '''
    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        radius: float = 0.0,
        color: str = 'black',
        filled: bool = False
    ) -> None:
        '''
        Initialize a Circle instance.

        Args:
            x (float): X-coordinate of the center. Defaults to 0.0.
            y (float): Y-coordinate of the center. Defaults to 0.0.
            radius (float): Radius of the circle. Defaults to 0.0.
            color (str): Circle color. Defaults to 'black'.
            filled (bool): Fill state. Defaults to False.
        '''
        super().__init__(x, y, color, filled)

        if radius >= 0:
            self.__radius = float(radius)
        else:
            self.__radius = 0.0

    @property
    def radius(self) -> float:
        '''
        Get the radius of the circle.

        Returns:
            float: The circle radius.
        '''
        return self.__radius

    @radius.setter
    def radius(self, value: float) -> None:
        '''
        Set the radius of the circle.

        Args:
            value (float): New radius value.

        Notes:
            Radius must be non-negative.
        '''
        if value >= 0:
            self.__radius = float(value)

    def get_area(self) -> float:
        '''
        Calculate the area of the circle.

        Returns:
            float: Circle area.
        '''
        return math.pi * self.__radius ** 2

    def get_perimetr(self) -> float:
        '''
        Calculate the circumference of the circle.

        Returns:
            float: Circle perimeter.
        '''
        return 2 * math.pi * self.__radius

    def get_diametr(self) -> float:
        '''
        Calculate the diameter of the circle.

        Returns:
            float: Circle diameter.
        '''
        return self.__radius * 2

    def __str__(self) -> str:
        '''
        Return a human-readable string representation of the circle.

        Returns:
            str: Detailed circle description.
        '''
        return f'radius: {self.__radius}\n' + super().__str__()

    def __repr__(self) -> str:
        '''
        Return a concise representation of the circle.

        Returns:
            str: Short formatted circle description.
        '''
        return f'radius: {int(self.__radius)} ' + super().__repr__()


class Rectangle(GeometricObject):
    '''
    A class representing a rectangle.
    '''
    def __init__(
        self,
        x: float = 0.0,
        y: float = 0.0,
        width: float = 0.0,
        height: float = 0.0,
        color: str = 'black',
        filled: bool = False
    ) -> None:
        '''
        Initialize a Rectangle instance.

        Args:
            x (float): X-coordinate. Defaults to 0.0.
            y (float): Y-coordinate. Defaults to 0.0.
            width (float): Rectangle width. Defaults to 0.0.
            height (float): Rectangle height. Defaults to 0.0.
            color (str): Rectangle color. Defaults to 'black'.
            filled (bool): Fill state. Defaults to False.
        '''
        super().__init__(x, y, color, filled)
        self.width = float(width)
        self.height = float(height)

    def set_width(self, width: float) -> None:
        '''
        Set the rectangle width.

        Args:
            width (float): New width value.

        Notes:
            Width must be non-negative.
        '''
        if width >= 0:
            self.width = float(width)

    def set_height(self, height: float) -> None:
        '''
        Set the rectangle height.

        Args:
            height (float): New height value.

        Notes:
            Height must be non-negative.
        '''
        if height >= 0:
            self.height = float(height)

    def get_width(self) -> float:
        '''
        Get the rectangle width.

        Returns:
            float: Rectangle width.
        '''
        return self.width

    def get_height(self) -> float:
        '''
        Get the rectangle height.

        Returns:
            float: Rectangle height.
        '''
        return self.height

    def get_area(self) -> float:
        '''
        Calculate the area of the rectangle.

        Returns:
            float: Rectangle area.
        '''
        return self.width * self.height

    def get_perimetr(self) -> float:
        '''
        Calculate the perimeter of the rectangle.

        Returns:
            float: Rectangle perimeter.
        '''
        return (self.width + self.height) * 2

    def __str__(self) -> str:
        '''
        Return a human-readable string representation of the rectangle.

        Returns:
            str: Detailed rectangle description.
        '''
        return f'width: {self.width}\nheight: {self.height}\n' \
        + super().__str__()

    def __repr__(self) -> str:
        '''
        Return a concise representation of the rectangle.

        Returns:
            str: Short formatted rectangle description.
        '''
        return f'width: {int(self.width)} height: {int(self.height)} ' \
        + super().__repr__()
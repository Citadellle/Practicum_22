from datetime import datetime


class Date:
    '''
    A class representing a calendar date.
    '''

    MONTHS = ['янв', 'фев', 'мар', 'апр', 'май', 'июн',
              'июл', 'авг', 'сен', 'окт', 'ноя', 'дек']

    def __init__(self, date_str: str) -> None:
        '''
        Initialize a Date instance.

        Args:
            date_str (str): Date string in 'dd.mm.yyyy' format.
        '''
        self._date = None

        # Call the setter
        self.date = date_str

    @property
    def date(self) -> str | None:
        '''
        Get the formatted date string.

        Returns:
            str | None: Formatted date in the form: 'day month year г' or None.
        '''
        if self._date is None:
            return None

        dt = datetime.strptime(self._date, '%d.%m.%Y')
        return f'{dt.day} {self.MONTHS[dt.month - 1]} {dt.year} г.'

    @date.setter
    def date(self, date_str: str) -> None:
        '''
        Validate and set the date.

        Args:
            date_str (str): Date string in 'dd.mm.yyyy' format.
        '''
        try:
            datetime.strptime(date_str, '%d.%m.%Y')
            self._date = date_str

        except:
            print('ошибка')
            self._date = None

    def get_dt(self) -> datetime | None:
        '''
        Convert the stored date to a datetime object.

        Returns:
            datetime | None: A datetime representation of the stored date, 
                            or None.
        '''
        if self._date is None:
            return None

        return datetime.strptime(self._date, '%d.%m.%Y')

    def to_timestamp(self) -> int | None:
        '''
        Convert the stored date to a Unix timestamp.

        Unix timestamp represents the number of seconds
        since 01.01.1970.

        Returns:
            int | None: Unix timestamp value, or None.
        '''
        if self._date is None:
            return None

        return int(self.get_dt().timestamp())

    def __str__(self) -> str:
        '''
        Return a string representation of the stored date.

        Returns:
            str: The original stored date string.
        '''
        return str(self._date)

    # ==
    def __eq__(self, other: object) -> bool:
        '''
        Check whether two Date objects are equal.

        Args:
            other (Date): Another Date object.

        Returns:
            bool: True if dates are equal, otherwise False.
        '''
        if not isinstance(other, Date):
            return False

        return self.get_dt() == other.get_dt()

    # !=
    def __ne__(self, other: object) -> bool:
        '''
        Check whether two Date objects are not equal.

        Args:
            other (Date): Another Date object.

        Returns:
            bool: True if dates are different, otherwise False.
        '''
        if not isinstance(other, Date):
            return False

        return self.get_dt() != other.get_dt()

    # <
    def __lt__(self, other: object) -> bool:
        '''
        Check whether this date is earlier than another date.

        Args:
            other (Date): Another Date object.

        Returns:
            bool: True if this date is earlier, otherwise False.
        '''
        if not isinstance(other, Date):
            return False

        return self.get_dt() < other.get_dt()

    # <=
    def __le__(self, other: object) -> bool:
        '''
        Check whether this date is earlier than or equal to another date.

        Args:
            other (Date): Another Date object.

        Returns:
            bool: True if this date is earlier than or equal to the other.
        '''
        if not isinstance(other, Date):
            return False

        return self.get_dt() <= other.get_dt()

    # >
    def __gt__(self, other: object) -> bool:
        '''
        Check whether this date is later than another date.

        Args:
            other (Date): Another Date object.

        Returns:
            bool: True if this date is later, otherwise False.
        '''
        if not isinstance(other, Date):
            return False

        return self.get_dt() > other.get_dt()

    # >=
    def __ge__(self, other: object) -> bool:
        '''
        Check whether this date is later than or equal to another date.

        Args:
            other (Date): Another Date object.

        Returns:
            bool: True if this date is later than or equal to the other.
        '''
        if not isinstance(other, Date):
            return False

        return self.get_dt() >= other.get_dt()
class AirTicket:
    '''
    A class representing an airline ticket.
    '''
    def __init__(
        self,
        passenger_name: str,
        _from: str,
        to: str,
        date_time: str,
        flight: str,
        seat: str,
        _class: str,
        gate: str
    ) -> None:
        '''
        Initialize an AirTicket instance.

        Args:
            passenger_name (str): Passenger full name.
            _from (str): Departure location.
            to (str): Destination location.
            date_time (str): Flight date and time.
            flight (str): Flight number.
            seat (str): Seat number.
            _class (str): Flight class.
            gate (str): Boarding gate.
        '''
        self.passenger_name = passenger_name
        self._from = _from
        self.to = to
        self.date_time = date_time
        self.flight = flight
        self.seat = seat
        self._class = _class
        self.gate = gate

    def __str__(self) -> str:
        '''
        Return a formatted string representation of the ticket.

        Returns:
            str: Formatted airline ticket information.
        '''
        return (f'|{self.passenger_name:<15}'
                f'|{self._from:<4}'
                f'|{self.to:<3}'
                f'|{self.date_time:<16}'
                f'|{self.flight:<20}'
                f'|{self.seat:<4}'
                f'|{self._class:<3}'
                f'|{self.gate:<5}|')


class Load:
    '''
    A class for loading airline ticket data from a file.
    '''
    data = []

    @classmethod
    def write(cls, file_name: str) -> list:
        '''
        Read ticket data from a file and create AirTicket objects.

        Args:
            file_name (str): Name of the file containing ticket data.

        Returns:
            list: A list of AirTicket objects.
        '''
        cls.data = []

        with open(file_name, 'r', encoding='utf-8') as file:
            next(file)

            for line in file:
                params = line.strip().strip(';').split(';')

                cls.data.append(AirTicket(*params))

        return cls.data
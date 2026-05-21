class Date:
    '''
    A class representing a date.
    '''

    MONTHS = ['янв', 'фев', 'мар', 'апр', 'май', 'июн',
              'июл', 'авг', 'сен', 'окт', 'ноя', 'дек']

    def __init__(self, date_str: str) -> None:
        '''
        Initialize a Date instance.

        Args:
            date_str (str): Date string in 'dd.mm.yyyy' format.
        '''
        self.date = date_str

    def __str__(self) -> str:
        '''
        Return a formatted string representation of the date.

        Returns:
            str: Formatted date string.
        '''
        day, month, year = self.date.split('.')
        return f'{day} {self.MONTHS[int(month) - 1]} {year} г.'


class User:
    '''
    A class representing a user.
    '''

    def __init__(self,
                 user_id: str,
                 nickname: str,
                 first_name: str,
                 last_name: str,
                 middle_name: str,
                 gender: str) -> None:
        '''
        Initialize a User instance.

        Args:
            user_id (str): User identifier.
            nickname (str): User nickname or login.
            first_name (str): User first name.
            last_name (str): User last name.
            middle_name (str): User middle name.
            gender (str): User gender.
        '''
        self.id = user_id
        self.nickname = nickname
        self.first_name = first_name
        self.last_name = last_name
        self.middle_name = middle_name
        self.gender = gender

    def __str__(self) -> str:
        '''
        Return a formatted string representation of the user.

        Returns:
            str: User information string.
        '''
        name_parts = [self.last_name, self.first_name, self.middle_name]
        full_name = ' '.join([part for part in name_parts if part])

        gender_return = f' GENDER: {self.gender}' if self.gender else ''

        return (f'ID: {self.id} LOGIN: {self.nickname} '
                f'NAME: {full_name}{gender_return}')


class Meeting:
    '''
    A class representing a work meeting.
    '''

    lst_meeting = []

    def __init__(self, id: str, date: Date, title: str) -> None:
        '''
        Initialize a Meeting instance.

        Args:
            id (str): Meeting identifier.
            date (Date): Meeting date.
            title (str): Meeting title.
        '''
        self.id = id
        self.date = date
        self.title = title
        self.employees = []

    def add_person(self, person: User) -> None:
        '''
        Add a participant to the meeting.

        Args:
            person (User): User object to add.

        Raises:
            TypeError: If the provided object is not a User instance.
        '''
        if not isinstance(person, User):
            raise TypeError

        self.employees.append(person)

    def count(self) -> int:
        '''
        Count the number of meeting participants.

        Returns:
            int: Number of participants.
        '''
        return len(self.employees)

    @classmethod
    def count_meeting(cls, date: Date) -> int:
        '''
        Count meetings on a specific date.

        Args:
            date (Date): Date to search for.

        Returns:
            int: Number of meetings on the given date.
        '''
        num = 0

        for meeting in cls.lst_meeting:
            if meeting.date.date == date.date:
                num += 1

        return num

    @classmethod
    def total(cls) -> int:
        '''
        Count the total number of meeting participants
        across all meetings.

        Returns:
            int: Total number of participants.
        '''
        return sum(meeting.count() for meeting in cls.lst_meeting)

    def __str__(self) -> str:
        '''
        Return a formatted string representation of the meeting.

        Returns:
            str: Meeting information and participant list.
        '''
        result = [f'Рабочая встреча {self.id}',
                  f'{self.date} {self.title}']

        for employee in self.employees:
            result.append(str(employee))

        return '\n'.join(result)


class Load:
    '''
    A class for loading meetings and users from files.
    '''

    @staticmethod
    def write(meetings_file: str,
              persons_file: str,
              pers_meetings_file: str) -> None:
        '''
        Load meetings, users, and participant relations from files.

        Args:
            meetings_file (str): File containing meeting data.
            persons_file (str): File containing user data.
            pers_meetings_file (str): File linking users to meetings.
        '''
        Meeting.lst_meeting = []

        users = {}
        meetings = {}

        with open(persons_file, 'r', encoding='utf-8') as file:
            next(file)

            for line in file:
                params = line.strip().split(';')

                if len(params) >= 6:
                    u_id = params[0]

                    user = User(
                        user_id=u_id,
                        nickname=params[1],
                        first_name=params[2],
                        last_name=params[3],
                        middle_name=params[4],
                        gender=params[5]
                    )

                    users[u_id] = user

        with open(meetings_file, 'r', encoding='utf-8') as file:
            next(file)

            for line in file:
                params = line.strip().split(';')

                if len(params) >= 3:
                    meeting = Meeting(
                        params[0],
                        Date(params[1]),
                        params[2]
                    )

                    meetings[params[0]] = meeting
                    Meeting.lst_meeting.append(meeting)

        with open(pers_meetings_file, 'r', encoding='utf-8') as file:
            next(file)

            for line in file:
                params = line.strip().split(';')

                if len(params) >= 2:
                    id_meet = params[0]
                    id_pers = params[1]

                    if id_meet in meetings and id_pers in users:
                        meetings[id_meet].add_person(users[id_pers])
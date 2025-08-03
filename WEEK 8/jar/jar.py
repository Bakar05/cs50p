class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError
        self._maximum_cookies = capacity
        self._num_of_cookies = 0

    def __str__(self):
        return "🍪" * self._num_of_cookies

    def deposit(self, n):
        if n < 0 or (self._num_of_cookies + n) > self._maximum_cookies:
            raise ValueError
        self._num_of_cookies += n

    def withdraw(self, n):
        if n < 0 or n > self._num_of_cookies:
            raise ValueError
        self._num_of_cookies -= n

    @property
    def capacity(self):
        return self._maximum_cookies

    @property
    def size(self):
        return self._num_of_cookies

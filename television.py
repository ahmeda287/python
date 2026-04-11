class Television:
    """
    A class representing a Television object.
    """

    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """
        Method to set the default instance variables of a Television object.
        """
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Method to toggle the television on or off.
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Method to mute or unmute the television when it is on.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Method to increase the television channel by one when the tv is on.
        Overflows to the minimum channel if already at the maximum.
        """
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        Method to decrease the television channel by one when the tv is on.
        Underflows to the maximum channel if already at the minimum.
        """
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        Method to increase the television volume by one when the tv is on.
        Unmutes the tv if it is muted. 
        Does not go above the maximum volume.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        Method to decrease the television volume by one when the tv is on.
        Unmutes the tv if it is muted. 
        Does not go below the minimum volume.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        Method to return the current state of the television as a string.
        If television is muted volume will return 0 regardless of state before it was muted
        :return: A string showing the power status, channel, and volume.
        """
        if self.__muted:
            return f"Power = {self.__status}, Channel = {self.__channel}, Volume = 0"
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"

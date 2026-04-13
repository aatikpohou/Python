""" Television class that replicates TV functionalities such as power control, volume up and down and channel navigation"""
class Television:
    
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    """Operate the television with default settings. The Tv starts power off, unmut with minimum volume and channel"""
    def __init__(self) -> None:

        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL
        self.__prev_volume: int = Television.MIN_VOLUME

    """The power button, Turn the tv on and off"""
    def power(self) -> None:

        self.__status = not self.__status


    """Mute the tv and save the volume, when unmjte the volume goes back to the previous"""
    def mute(self) -> None:
        if self.__status:
            if not self.__muted:
                self.__prev_volume = self.__volume
                self.__volume = Television.MIN_VOLUME
                self.__muted = True
            else:
                self.__volume = self.__prev_volume
                self.__muted = False
                
    """Change the channel up, only works when the Tv is on and stops when the maximum channel is reached"""
    def channel_up(self) -> None:
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

              
    """Change the channel down, only works when the tv is on and stopps when the minimum channel is reached""" 
    def channel_down(self) -> None:
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1
                
    """Increase the volume by one level,only works when the tv is on, when mute, the volume goes to zero and when unmute the volume go back to the previous"""
    def volume_up(self) -> None:
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__prev_volume
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
            self.__prev_volume = self.__volume
            
    """Decrease the volume by one level,only works when the tv is on, when mute, the volume goes to zero and when unmute the volume go back to the previous"""
    def volume_down(self) -> None:
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__prev_volume
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1
            self.__prev_volume = self.__volume
            
    """Shows a string representation of the tv current status"""
    def __str__(self) -> str:

        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"


"""notes:
cant read an empty buffer
read only once
read in the order thy are written 

full buffer cant be writtne to
read frees up a spot
read order is FIFO (queue order)
afte clear, items cant be read
clear is no op when buffer is empty

if buffer is not full, overwrite is like write 
if buffer is full, overwrite replaces oldest item
overwrite replaces oldest item even after a read

states:
1. empty
2. filling
3. filled

behaviors
1. valid at what state
2. effect on the state
3. return
4. errors raised
"""

from enum import Enum, auto
from collections import deque

class BufferFullException(BufferError):
    """Exception raised when CircularBuffer is full.

    message: explanation of the error.

    """
    def __init__(self, message):
        pass


class BufferEmptyException(BufferError):
    """Exception raised when CircularBuffer is empty.

    message: explanation of the error.

    """
    def __init__(self, message):
        pass


class State(Enum):
    EMPTY = auto()
    FILLING = auto()
    FILLED = auto()

class CircularBuffer:
    """
    Class for representing a circular buffer with size capacity.
    """
    def __init__(self, capacity):
        self.state = State.EMPTY
        self.capacity = capacity
        self.buffer = deque()

    def read(self) -> str:
        """
        1. valid at what state: not EMPTY
        2. effect on the state: FILLED -> FILLING or FILLING -> EMPTY
        3. return: value
        4. errors raised: raise on empty 

        cant read an empty buffer
        read only once
        read in the order thy are written   
        read frees up a spot
        read order is FIFO (queue order)
        afte clear, items cant be read
        """
        if self.state == State.EMPTY:
            raise BufferEmptyException("Circular buffer is empty")

        # pop from buffer
        value = self.buffer.popleft()
        # change state possibly
        if self.state == State.FILLED:
            self.state = State.FILLING

        if len(self.buffer) == 0:
            self.state = State.EMPTY

        return value

    def write(self, data):
        """
        1. valid at what state: not FILLED
        2. effect on the state: empty to filling or filling to filled
        3. return NA
        4. errors raised: buffer full   
        """
        if self.state == State.FILLED:
            raise BufferFullException("Circular buffer is full")

        # append data to buffer
        self.buffer.append(data)
        # change state possibly 
        if self.state == State.EMPTY:
            self.state = State.FILLING
        
        if len(self.buffer) == self.capacity:
            self.state = State.FILLED
        

    def overwrite(self, data):
        """
        if buffer is not full, overwrite is like write 
        if buffer is full, overwrite replaces oldest item
        overwrite replaces oldest item even after a read    
        1. valid at what state: always
        2. effect on the state: na
        3. return
        4. errors raised: na
        """
        if self.state == State.FILLED:
            self.buffer.popleft()
            self.buffer.append(data)
            return

        self.buffer.append(data)


    def clear(self):
        """
        read order is FIFO (queue order)
        afte clear, items cant be read
        clear is no op when buffer is empty
        1. valid at what state: always
        2. effect on the state: filled to empty, filling to empty
        3. return: na
        4. errors raised: na    
        """
        self.buffer.clear()
        self.state = State.EMPTY

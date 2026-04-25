from .array import Array
from .obj import Object


class FileReader:

    _WHITESPACE = b'\t\n\r '
    _READBUF_CHUNK_SIZE = 1024*1024

    def __init__(self, file, encoding="utf-8"):
        self.file = file
        # TODO: Support encodings where basic shortest characters are longer than one byte (e.g. UTF-16 and UTF-32)!
        self.encoding = encoding

        # This buffer is for reading and peeking
        self.readbuf = b''
        self.readbuf_read = 0
        self.readbuf_pos = 0

    def read(self, read_all=False, to_python=False):
        # "to_python" cannot be set without "read_all"
        pass

    def _skip_whitespace(self):
        pass

    def _get(self):
        pass

    def _read(self, amount):
        pass

    def _peek(self):
        pass

    def _is_next(self, s):
        pass

    def _skip_if_next(self, s):
        """ If next bytes are same as in 's', then skip them and return True.
        """
        pass

    def _ensure_readbuf_left(self, minimum_left):
        pass

    def _tell_read_pos(self):
        pass

    def _seek(self, pos):
        # If position is at the area of
        # readbuffer, then just rewind it.
        pass

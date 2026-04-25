import sys


if sys.version[0] == '2':
    string_types = basestring
else:
    string_types = str


class Object:

    _GET_METHOD_RAISE_EXCEPTION = 0
    _GET_METHOD_RETURN_DEFAULT = 1
    _GET_METHOD_RETURN_BOOLEAN = 2

    def __init__(self, reader, read_all):
        self.reader = reader
        self.begin_pos = self.reader._tell_read_pos()
        self.length = -1

        if not read_all:
            return

        self._read_all()

    def keys(self):
        pass

    def values(self):
        pass

    def items(self):
        pass

    def iteritems(self):
        pass

    def get(self, key, default=None):
        pass

    def to_python(self):
        pass

    def _read_all(self, to_python=False):
        """ Reads and validates all bytes in
        the Object. Also counts its length.

        If 'to_python' is set to true, then returns dict.
        """
        pass

    def __contains__(self, key):
        return self._get(key, None, Object._GET_METHOD_RETURN_BOOLEAN)

    def __getitem__(self, key):
        return self._get(key, None, Object._GET_METHOD_RAISE_EXCEPTION)

    def _get(self, key, default, method):

        pass

    def __len__(self):
        if self.length < 0:
            self._read_all()
        return self.length

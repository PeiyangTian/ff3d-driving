"""Best-effort NAS telemetry, separate from authoritative worker exit codes."""

import errno
import json

TRANSIENT = {523, errno.EIO, errno.ESTALE, errno.ETIMEDOUT, errno.EAGAIN, errno.EINTR}


def best_effort(write, *args, **kwargs):
    try:
        write(*args, **kwargs)
        return True
    except OSError as error:
        if error.errno not in TRANSIENT:
            raise
        return False


def cached_exists(path):
    try:
        return path.is_file()
    except OSError as error:
        if error.errno not in TRANSIENT:
            raise
        return False


class ShardCounts:
    def __init__(self):
        self.last = {}

    def total(self, paths):
        result = 0
        for path in paths:
            key = str(path)
            try:
                value = max(0, int(json.loads(path.read_text())["done"]))
                self.last[key] = max(value, self.last.get(key, 0))
            except FileNotFoundError:
                pass
            except (ValueError, KeyError):
                pass
            except OSError as error:
                if error.errno not in TRANSIENT:
                    raise
            result += self.last.get(key, 0)
        return result

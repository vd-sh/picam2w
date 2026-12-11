import os
import logging

LOG_FILE = "/home/pi/picam2w.log"
MAX_SIZE = 5 * 1024 * 1024
KEEP_SIZE = 1 * 1024 * 1024


def trim_log(path):
    with open(path, "r+b") as f:
        f.seek(-KEEP_SIZE, os.SEEK_END)
        data = f.read()
        first_line_end = data.find(b"\n")
        if first_line_end != -1:
            data = data[first_line_end + 1:]
        f.seek(0)
        f.write(data)
        f.truncate()


class SizeLimitedHandler(logging.FileHandler):
    def emit(self, record):
        try:
            if os.path.getsize(self.baseFilename) >= MAX_SIZE:
                self.flush()
                trim_log(self.baseFilename)
        except OSError:
            pass
        super().emit(record)


def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    handler = SizeLimitedHandler(LOG_FILE)
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s: %(message)s"))
    logger.addHandler(handler)
    return logger

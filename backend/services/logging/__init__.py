import logging
from datetime import datetime
from os import mkdir
from os.path import isdir


if not isdir("logging"):
    mkdir("logging")

date = datetime.now().strftime("%Y-%m-%d.txt")


def get_logger(name=__file__, file=f"logging/{date}", encoding="utf-8"):
    log = logging.getLogger(name)

    if log.handlers:
        return log

    log.setLevel(logging.DEBUG)
    log.propagate = False

    formatter = logging.Formatter(
        "[%(asctime)s] %(filename)s:%(lineno)d %(levelname)-8s %(message)s"
    )

    file_handler = logging.FileHandler(file, encoding=encoding)
    file_handler.setFormatter(formatter)
    log.addHandler(file_handler)

    return log

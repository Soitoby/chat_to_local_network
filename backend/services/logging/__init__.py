import logging
import sys
from os import mkdir
from os.path import isdir

from datetime import datetime

if not isdir("logging"):
    mkdir("logging")
date = datetime.now().strftime("%Y-%m-%d.txt")

def get_logger(name=__file__, file=f'logging/{date}', encoding='utf-8'):
    log = logging.getLogger(name)
    log.setLevel(logging.DEBUG)

    formatter = logging.Formatter('[%(asctime)s] %(filename)s:%(lineno)d %(levelname)-8s %(message)s')

    fh = logging.FileHandler(file, encoding=encoding)
    fh.setFormatter(formatter)
    log.addHandler(fh)

    sh = logging.StreamHandler(stream=sys.stdout)
    sh.setFormatter(formatter)
    log.addHandler(sh)

    return log

if __name__ == '__main__':
    get_logger().debug('foo')
    log.debug('bar')

    print('')
    print('foo')
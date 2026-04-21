import logging
from logging import DEBUG

from typing import Literal
from os import mkdir
from os.path import isdir

from datetime import datetime
# check folder
if not isdir("logging"):
    mkdir("logging")

#config log
date = datetime.now().strftime("%Y-%m-%d.txt")
logging.basicConfig(level=DEBUG,filename=f"logging/{date}",format='%(asctime)s %(levelname)s %(message)s',filemode="w")    

# add defoult log
def Log(message:str,type:Literal["debug","info","warning","error","critical"]):
    match(type):
        case "debug":
            logging.debug(msg=message)
        case "info":
            logging.info(msg=message)
        case "warning":
            logging.info(msg=message)
        case "error":
            logging.info(msg=message)
        case "critical":
            logging.info(message)
        case _:
            logging.debug("no type logging")

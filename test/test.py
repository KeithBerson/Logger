#!/usr/bin/python3

import os
from logger import Logger,FileLogger,SysLogger

SCRIPT_NAME = str(os.path.basename(__file__))

log=Logger("test.log",SCRIPT_NAME,verbose=True)
log.info("this is an info log")
log.warning("this is a warning log")
log.error("this is an error log")

flog=FileLogger("test.log","flog",verbose=True)
flog.info("file only info")
flog.warning("file only warning")
flog.error("file only error")

slog=SysLogger("slog",verbose=True)
slog.info("syslog only info")
slog.warning("syslog only warning")
slog.error("syslog only error")

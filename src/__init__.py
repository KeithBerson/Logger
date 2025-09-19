# Author: Keith Berson

"""
Classes to standardize logging, allow logs to be written to a file, to the system logs, or both, all with 
a verbose option to echo to the screen. Messages can classified as information, warnings and error, and 
will labeled so when logged.

This module exports the following functions:
    Logger     log to both a file and to the system logs
    SysLogger  log to the system logs
    FileLogger log to a file

"""

# --------------------------------------------------------------------
# public interface

import logging
from abc import ABC
from datetime import datetime
from systemd.journal import JournalHandler

class BaseLogger(ABC):
    """ Abstract class to log information in a uniform standard """
    def __init__(self,name,verbose,level):
        """ constructor, generates the object's logger """
        self.logger_ = logging.getLogger(name)
        self.logger_.setLevel(level)
        self.verbose_=verbose

    def __del__(self):
        """ destructor, cleans up log handlers """
        handlers = self.logger_.handlers[:]
        for handler in handlers:
            handler.close()
            self.logger_.removeHandler(handler)

    def _getFileHandler(self,log_file):
        """ create a handler for a log file """
        formatter = logging.Formatter('%(asctime)s %(levelname)7s | %(message)s','%Y-%m-%d %H:%M:%S')
        handler = logging.FileHandler(log_file)
        handler.setFormatter(formatter)
        return handler

    def _getSysHandler(self,name):
        """ create a handler for the system log """
        formatter = logging.Formatter('%(levelname)7s | %(message)s')
        handler=JournalHandler(SYSLOG_IDENTIFIER=name)
        handler.setFormatter(formatter)
        return handler

    def info(self,text):
        """ log information """
        if self.verbose_:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"{now}    INFO |{text}")
        self.logger_.info(text)

    def warning(self,text):
        """ log warnings """
        if self.verbose_:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"{now} WARNING |{text}")
        self.logger_.warning(text)

    def error(self,text):
        """ log errors """
        if self.verbose_:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"{now}   ERROR |{text}")
        self.logger_.error(text)

class Logger(BaseLogger):
    """ Class to log information to both file and system logs """
    def __init__(self,log_file,name,verbose=False, level=logging.INFO):
        """ constructor; sets the format for the loggers"""
        super().__init__(name,verbose,level)

        self.logger_.addHandler(self._getFileHandler(log_file))
        self.logger_.addHandler(self._getSysHandler(name))

class SysLogger(BaseLogger):
    """ Class to log information to system logs """

    def __init__(self,name,verbose=False, level=logging.INFO):
        """ constructor; sets the format and adds the handler """
        super().__init__(name,verbose,level)

        self.logger_.addHandler(self._getSysHandler(name))

class FileLogger(BaseLogger):
    """ Class to log information to a log file """
    def __init__(self,log_file,name,verbose=False, level=logging.INFO):
        """ constructor; sets the format and adds the handler """
        super().__init__(name,verbose,level)

        self.logger_.addHandler(self._getFileHandler(log_file))


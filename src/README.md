# logger

## Overview

Classes to standardize logging, allows messages to be written to a file, the screen and to system logs,
all with uniform format with date and timestamp. Messages can be classified as information, warning or
error, and will be tagged as such when logged.

## Usage

Add in your import section of your Python script the type of logger you require

```
from logger import Logger,FileLogger,SysLogger
```

Common methods

``` 
    my_log.info(msg)
```
- Record message as information

```
my_log.warning(msg)
```
- Record message a warning log

```
my_log.error(msg)
```
- Record message an error log

## Note: the identifier passed into the logger is used to tag the log message when writing to the system logs but also find an exiting logger using the same name and works across processes, so be careful when using more than one logger in the same script (don't use the same identifier).

## Classes


```
class FileLogger
```
- log to a file

```
my_log=FileLogger( log_name, identifier [,verbose] )
```

where
- log name: The path to the log file (path must exist)
- identifier: The identifier name for the - logged message
- verbose(optional): If set true, log messages will echo to the screen (defaults to false)



```
class SysLogger
```
- log to system logs

```
    my_log=SysLogger( identifier [,verbose] )
```
where
- identifier: - The identifier name for the - logged message
- verbose(optional): If set true, log messages will echo to the screen (defaults to false)




```
class Logger
```
- logs to both a file and the system logs

```
    my_log=Logger( log_name, identifier [,verbose] )
``` 
where

- log name: The path to the log file (path must exist)
- identifier: The identifier name for the logged message
- verbose(optional): If set true, log messages will echo to the screen (defaults to false)





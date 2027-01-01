#!/bin/bash
# Prints "busy" when more than 5 jobs are waiting, else "ok". Usage: queue.sh COUNT
count=$1
if [ "$count" -gt 5 ]; then
  echo "busy"
else
  echo "ok"
fi

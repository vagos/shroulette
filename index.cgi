#!/bin/sh

command=$(ls -1 /bin /sbin /usr/bin /usr/sbin 2>/dev/null | shuf -n 1)

printf 'Content-Type: text/plain\r\n'
printf 'Cache-Control: no-store\r\n'
printf '\r\n'
printf '%s\n' "$command"

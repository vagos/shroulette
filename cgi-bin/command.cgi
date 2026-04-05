#!/bin/sh

command='echo "hello from shroulette"'

printf 'Content-Type: text/plain\r\n'
printf 'Cache-Control: no-store\r\n'
printf '\r\n'
printf '%s\n' "$command"

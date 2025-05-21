#!/bin/bash

filenow=$(cat filenow.txt)

pylint --disable=C0114,R0903,C0116,C0115,R0901,C0301,C0415,C0103,E1101 **/*.py | tee pylint.txt
score=$(sed -n 's/^Your code has been rated at \([-0-9.]*\)\/.*/\1/p' pylint.txt)
score=$(awk "BEGIN {print $score * 10}")
score=$(echo $score | awk '{print int($1)}')
if (( "$score < 80" )); then
    echo "0" > result.txt
    exit 0
fi
echo "1" > result.txt
exit 0
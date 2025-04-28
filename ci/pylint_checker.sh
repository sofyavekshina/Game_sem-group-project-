#!/bin/bash

filenow=$(cat filenow.txt)
pylint $filenow --disable=E1101,E0401 | tee pylint.txt
score=$(sed -n 's/^Your code has been rated at \([-0-9.]*\)\/.*/\1/p' pylint.txt)
score=$(awk "BEGIN {print $score * 10}")
score=$(echo $score | awk '{print int($1)}')
if (( "$score < 75" )); then
    echo "0" > result.txt
    exit 0
fi
echo "1" > result.txt
exit 0
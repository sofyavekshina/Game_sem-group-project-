#!/bin/bash

python3 tests_run.py > unittest_result.txt 2>&1

cat unittest_result.txt

if [ $(grep -o "OK" unittest_result.txt | wc -l) -eq 2 ]; then
    echo "1" > result.txt
else
    echo "0" > result.txt
fi

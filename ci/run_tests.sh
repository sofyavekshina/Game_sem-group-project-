#!/bin/bash

python3 run_tests.py > unittest_result.txt 2>&1

cat unittest_result.txt

if grep -q "OK" unittest_result.txt; then
    echo "1" > result.txt
else
    echo "0" > result.txt
fi
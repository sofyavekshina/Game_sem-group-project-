#!/bin/bash

filenow=$(cat filenow.txt)

if [ -f "$filename" ]; then
    cpplint $filenow | tee cpplint.txt
    if grep -q "Total errors found" cpplint.txt; then
        score=$(grep "Total errors found:" cpplint.txt | sed 's/Total errors found: //')
        if (( "$score > 5" )); then
            echo "0" > result.txt
            exit 0
        fi
    fi
    echo "1" > result.txt
    exit 0
else
    echo "1" > result.txt
    exit 0
fi
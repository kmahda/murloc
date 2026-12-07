#!/bin/bash
fail=0
for input in tests/*.in; do
    expected="${input%.in}.out"
    if TERM=dumb python3.14 murloc.py < "$input" | diff -u "$expected" -; then
        echo "PASS $input"
    else
        echo "FAIL $input"
        fail=1
    fi
done
exit $fail
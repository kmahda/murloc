# Golden tests. Run from the repo root: ./run_tests.sh
# .out rule: write the screen you expect; on every prompt line delete what the
# player types and the Enter after it (the prompt line joins the next output).
# On FAIL the diff goes through cat -A: $ = end of line, ^I = tab, ^[ = escape code.
fail=0
for input in tests/*.in; do
    expected="${input%.in}.out"
    actual=$(mktemp)
    TERM=dumb python3.14 murloc.py < "$input" > "$actual"
    if diff -q "$expected" "$actual" > /dev/null; then
        echo "PASS $input"
    else
        diff -u "$expected" "$actual" | cat -A
        echo "FAIL $input"
        fail=1
    fi
    rm -f "$actual"
done
exit $fail
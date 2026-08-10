*This project was made by lhaydar as part of the 42 curriculum*

A "Cyber Archives" themed module exploring file I/O, streams, and exception
handling in Python: opening and reading files safely, writing/transforming
data

## Exercises

### ex0 — `ft_ancient_text.py`
Opens a file given as a command line argument, prints its contents, then
closes the file. Reports an error if the file can't be opened.

```sh
python3 ex0/ft_ancient_text.py <file>
```

### ex1 — `ft_archive_creation.py`
Reads a file, appends a `#` marker to the end of each line, displays the
transformed content, then optionally saves it to a new file whose name is
requested via `input()`.

```sh
python3 ex1/ft_archive_creation.py <file>
```

### ex2 — `ft_stream_management.py`
Same transformation pipeline as ex1, but interacts with the streams
directly: errors are written to `sys.stderr` instead of `stdout`, and the
new filename is read from `sys.stdin` instead of using `input()`.

```sh
python3 ex2/ft_stream_management.py <file>
```

### ex3 — `ft_vault_security.py`
Defines `secure_archive(filename, action="read", content="")`, a helper
that reads from or writes to a file and always returns a `(success, result)`
tuple instead of letting exceptions propagate. `main()` demonstrates it
against a missing file, a permission denied file, a normal read, and a
write.

```sh
python3 ex3/ft_vault_security.py
```



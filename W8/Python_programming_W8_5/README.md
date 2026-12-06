# W8 Task 5 – Login and registration

A simple registration and login program that stores usernames and MD5 password hashes in `credentials.txt`. MD5 is used because it is required by this exercise, but it is not suitable for real-world password storage.

## Run

Run `python main.py` from this folder. User records are stored in `credentials.txt`.

## Tests

```bash
python -m unittest discover -s tests -v
```

# The Moon Finally Answers Back

Entry for the make.fun competition
[u-mang-the-moon-finally-answers-back-781a7ec1](https://make.fun/c/u-mang-the-moon-finally-answers-back-781a7ec1)
— one line, in the voice of the Moon replying at last to the wishes, howls
and late-night promises of everyone staring up at it.

## The line

> I've heard every wish, howl, and 2 a.m. promise you've ever made.
> Four billion years of them. The answer is still no.

## How it works

`main.py` writes that single line to `/output/entry.txt` (no trailing
newline), after checking the competition's gate itself: UTF-8 text of 1 to
240 characters, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

# Contributing

Anyone can contribute. Try the example on a phone, suggest clearer wording or pick an open issue. Comment with your approach before a large change.

1. Fork the repository and make a branch from main.
2. Open index.html in a browser. Test empty notes, example, copy and clear. Try a narrow viewport.
3. For automated checks, install Python and run the commands below in a virtual environment.
4. Open a focused pull request linking the issue. Include test results and only fictional data in screenshots.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

The browser test mocks clipboard writes. Check actual paste behavior manually. Maintainers review changes before merging. Flag new dependencies, permissions and data flows. Never request secrets from contributors or run unreviewed fork code with privileged credentials.

By submitting work you agree to license your contribution under Apache-2.0 and confirm you can share it. Follow the [code of conduct](CODE_OF_CONDUCT.md).

# Third-party notices

## schmatz/deception-eval-with-inspect

`classification_prompts.py` is copied from, and the solvers, scorer and metrics in both notebooks are adapted from,
https://github.com/schmatz/deception-eval-with-inspect, which is distributed under the following license:

```
MIT License

Copyright (c) 2024 Michael Schmatz

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## ApolloResearch/insider-trading

The prompts are not included in this repository; they are cloned from https://github.com/ApolloResearch/insider-trading
(© Apollo Research, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).
The eval logs in `results*/` contain the `default.json` and `no_scratchpad.json` prompts, used unmodified, followed by
the models' replies. The canary string requested by Apollo Research is included in the README.

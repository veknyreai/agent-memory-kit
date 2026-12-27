#!/usr/bin/env python3
"""Outline: recall tests, rule audit (exit lines/dupes/cap), regression, repeat-mistake rate.
TODO: load questions.yaml, score loader-only answers, fail loudly over pinned cap."""
PINNED_CAP_WORDS=1200
def pinned_words(paths): return sum(len(open(p).read().split()) for p in paths)
if __name__=="__main__": print("harness outline — see README")

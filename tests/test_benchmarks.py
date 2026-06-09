import pytest

from textmetrics import levenshtein, ngram_counts, word_frequencies

SAMPLE_TEXT = (
    "the quick brown fox jumps over the lazy dog "
    "the quick brown fox jumps over the lazy dog "
    "the quick brown fox jumps over the lazy dog"
)

LONG_TEXT = " ".join([SAMPLE_TEXT] * 10)


def test_word_frequencies_benchmark(benchmark):
    result = benchmark(word_frequencies, LONG_TEXT)
    assert "the" in result


def test_levenshtein_benchmark(benchmark):
    result = benchmark(levenshtein, "exponential", "polynomial")
    assert result == 6


def test_ngram_counts_benchmark(benchmark):
    result = benchmark(ngram_counts, LONG_TEXT)
    assert "th" in result

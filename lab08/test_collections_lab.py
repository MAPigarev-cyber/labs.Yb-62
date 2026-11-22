import pytest
from collections_lab import (
    word_counts, common_topics, all_topics,
    totals_by_category, titles_in_category, generate_my_records)

def test_word_counts():
    assert word_counts("Python, python! SQL.") == {"python": 2, "sql": 1}
    assert word_counts("!!!") == {}
    assert word_counts("") == {}

def test_common_topics():
    assert common_topics(["Python", "sql", "python"], ["sql", "git", "python"]) == ["python", "sql"]
    assert common_topics(["python"], ["sql"]) == []
    assert common_topics([], ["python"]) == []

def test_all_topics():
    assert all_topics(["Python", "sql"], ["git", "python"]) == ["git", "python", "sql"]
    assert all_topics([], ["sql"]) == ["sql"]

def test_totals_by_category():
    records = [
        {"title": "A", "category": "main", "amount": 5},
        {"title": "B", "category": "extra", "amount": 2},
        {"title": "C", "category": "main", "amount": 3},]
    assert totals_by_category(records) == {"main": 8, "extra": 2}
    assert totals_by_category([]) == {}

def test_titles_in_category():
    records = [
        {"title": "A", "category": "main", "amount": 5},
        {"title": "B", "category": "extra", "amount": 2},
        {"title": "C", "category": "main", "amount": 3},]
    assert titles_in_category(records, "main") == ["A", "C"]
    assert titles_in_category(records, "unknown") == []
    
def test_original_records_unchanged():
    records = generate_my_records()
    copy_records = [r.copy() for r in records]
    
    totals_by_category(records)
    titles_in_category(records, "Классика")
    
    assert records == copy_records

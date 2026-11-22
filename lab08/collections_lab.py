
# ОБЯЗАТЕЛЬНЫЕ ЗАДАНИЯ


def word_counts(text):
    
    if not text:
        return {}
    
    words = text.lower().split()
    cleaned_words = [word.strip(".,!?;") for word in words]
    
    counts = {}
    for word in cleaned_words:
        if word:  
            counts[word] = counts.get(word, 0) + 1
    return counts

def print_word_counts(counts):
    
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")

def common_topics(first, second):
    
    
    set1 = set(topic.lower() for topic in first)
    set2 = set(topic.lower() for topic in second)
    return sorted(list(set1 & set2))

def all_topics(first, second):
    
    set1 = set(topic.lower() for topic in first)
    set2 = set(topic.lower() for topic in second)
    return sorted(list(set1 | set2))



# ИНДИВИДУАЛЬНЫЙ ВАРИАНТ 2


def generate_my_records():
    
    return [
        {"title": "Война и мир", "category": "Классика", "amount": 5},
        {"title": "Преступление и наказание", "category": "Классика", "amount": 3},
        {"title": "1984", "category": "Антиутопия", "amount": 7},
        {"title": "Мы", "category": "Антиутопия", "amount": 2},
        {"title": "Гарри Поттер", "category": "Фэнтези", "amount": 10}
    ]

def totals_by_category(records):
    
    totals = {}
    for record in records:
        category = record["category"]
        amount = record["amount"]
        totals[category] = totals.get(category, 0) + amount
    return totals

def titles_in_category(records, category):
    
    
    target_cat = category.lower()
    return [r["title"] for r in records if r["category"].lower() == target_cat]


# ИНТЕРАКТИВНЫЙ ЗАПУСК 

if __name__ == "__main__":
    print("--- Проверка обязательных заданий ---")
    test_text = "Python, python! SQL."
    counts = word_counts(test_text)
    print(f"word_counts('{test_text}') -> {counts}")
    
    print("\nВывод по алфавиту:")
    print_word_counts(counts)
    
    print("\n--- Проверка индивидуального варианта ---")
    records = generate_my_records()
    
    print("Сводка по категориям:")
    
    summary = totals_by_category(records)
    for cat in sorted(summary):
        print(f"{cat}: {summary[cat]}")
        
    print("\nПоиск по категории 'Классика':")
    print(titles_in_category(records, "Классика"))
    
    print("\nДополнительно (Сортировка по сумме убыванию, затем по названию):")
    
    sorted_items = sorted(summary.items(), key=lambda item: (-item[1], item[0]))
    print(sorted_items)
    
    

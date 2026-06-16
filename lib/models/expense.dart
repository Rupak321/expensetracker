enum Category {
  food,
  transport,
  shopping,
  entertainment,
}

class Expense {
  final String title;
  final double amount;
  final Category category;
  final DateTime date;

  Expense({
    required this.title,
    required this.amount,
    required this.category,
    required this.date,
  });

  // ✅ Convert object → Map
  Map<String, dynamic> toMap() {
    return {
      'title': title,
      'amount': amount,
      'category': category.name,
      'date': date.toIso8601String(),
    };
  }

  // ✅ Convert Map → object
  factory Expense.fromMap(Map<String, dynamic> map) {
    return Expense(
      title: map['title'],
      amount: (map['amount'] as num).toDouble(),
      category: Category.values.firstWhere(
        (e) => e.name == map['category'],
      ),
      date: DateTime.parse(map['date']),
    );
  }
}
enum Category {
  food,
  transport,
  shopping,
  entertainment,
}

// Expense Model Class
class Expense {
  final String title;
  final double amount;
  final Category category;
  final DateTime date;

  // Constructor
  Expense({
    required this.title,
    required this.amount,
    required this.category,
    required this.date,
  });
}
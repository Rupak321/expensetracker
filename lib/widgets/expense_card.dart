import 'package:flutter/material.dart';
import '../models/expense.dart';

class ExpenseCard
    extends StatelessWidget {

  final Expense expense;
  final VoidCallback
      onDelete;

  const ExpenseCard({
    super.key,
    required this.expense,
    required this.onDelete,
  });

  IconData getCategoryIcon() {
    switch (
        expense.category) {
      case Category.food:
        return Icons.fastfood;

      case Category.transport:
        return Icons
            .directions_car;

      case Category.shopping:
        return Icons
            .shopping_bag;

      case Category.entertainment:
        return Icons.movie;
    }
  }

  Color getCategoryColor() {
    switch (
        expense.category) {
      case Category.food:
        return Colors.orange;

      case Category.transport:
        return Colors.blue;

      case Category.shopping:
        return Colors.purple;

      case Category.entertainment:
        return Colors.green;
    }
  }

  @override
  Widget build(
      BuildContext context) {
    return Card(
      margin:
          const EdgeInsets.symmetric(
        horizontal: 12,
        vertical: 6,
      ),

      child: ListTile(
        leading: CircleAvatar(
          backgroundColor:
              getCategoryColor(),
          child: Icon(
            getCategoryIcon(),
            color:
                Colors.white,
          ),
        ),

        title:
            Text(expense.title),

        subtitle: Text(
          "${expense.category.name} • "
          "${expense.date.day}/"
          "${expense.date.month}/"
          "${expense.date.year}",
        ),

        trailing: Row(
          mainAxisSize:
              MainAxisSize.min,
          children: [
            Text(
              "Rs ${expense.amount}",
            ),

            IconButton(
              onPressed:
                  onDelete,
              icon:
                  const Icon(
                Icons.delete,
                color:
                    Colors.red,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
import 'package:flutter/material.dart';
import '../models/expense.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  // List to store expenses
  final List<Expense> _expenses = [];

  @override
  void initState() {
    super.initState();

    // Dummy data for testing
    _expenses.addAll([
      Expense(
        title: "Burger",
        amount: 250,
        category: Category.food,
        date: DateTime.now(),
      ),
      Expense(
        title: "Taxi",
        amount: 500,
        category: Category.transport,
        date: DateTime.now(),
      ),
    ]);
  }

  // Add Expense
  void addExpense(Expense expense) {
    setState(() {
      _expenses.add(expense);
    });
  }

  // Delete Expense
  void deleteExpense(Expense expense) {
    setState(() {
      _expenses.remove(expense);
    });
  }

  // Total Amount
  double getTotalAmount() {
    double total = 0;

    for (var expense in _expenses) {
      total += expense.amount;
    }

    return total;
  }

  // Total Transactions
  int getTotalCount() {
    return _expenses.length;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("Expense Tracker"),
      ),
      body: Column(
        children: [
          // Summary Section
          Padding(
            padding: const EdgeInsets.all(12),
            child: Column(
              children: [
                Text(
                  "Total: Rs ${getTotalAmount()}",
                  style: const TextStyle(fontSize: 18),
                ),
                Text(
                  "Transactions: ${getTotalCount()}",
                  style: const TextStyle(fontSize: 16),
                ),
              ],
            ),
          ),

          // Expense List
          Expanded(
            child: ListView.builder(
              itemCount: _expenses.length,
              itemBuilder: (context, index) {
                final expense = _expenses[index];

                return Card(
                  margin: const EdgeInsets.symmetric(
                      horizontal: 10, vertical: 5),
                  child: ListTile(
                    title: Text(expense.title),
                    subtitle: Text(
                      "${expense.category.name} | ${expense.date.toLocal().toString().split(' ')[0]}",
                    ),
                    trailing: Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Text("Rs ${expense.amount}"),
                        IconButton(
                          icon: const Icon(Icons.delete, color: Colors.red),
                          onPressed: () {
                            deleteExpense(expense);
                          },
                        ),
                      ],
                    ),
                  ),
                );
              },
            ),
          ),
        ],
      ),

      floatingActionButton: FloatingActionButton(
        onPressed: () {
          // Will connect to Add Expense screen later
        },
        child: const Icon(Icons.add),
      ),
    );
  }
}
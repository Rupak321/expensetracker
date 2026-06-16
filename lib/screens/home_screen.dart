import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../models/expense.dart';
import '../widgets/expense_card.dart';
import 'add_expense_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  List<Expense> expenses = [];

  @override
  void initState() {
    super.initState();
    loadExpenses();
  }

  // SAVE DATA
  Future<void> saveExpenses() async {
    final prefs = await SharedPreferences.getInstance();

    final List<String> data = expenses.map((e) {
      return jsonEncode(e.toMap());
    }).toList();

    await prefs.setStringList('expenses', data);

    print("Saved: ${data.length}");
  }

  // LOAD DATA
  Future<void> loadExpenses() async {
    final prefs = await SharedPreferences.getInstance();

    final List<String>? data = prefs.getStringList('expenses');

    if (data == null) {
      print("No saved data found");
      return;
    }

    final loaded = data.map((item) {
      return Expense.fromMap(jsonDecode(item));
    }).toList();

    setState(() {
      expenses = loaded;
    });

    print("Loaded: ${loaded.length}");
  }

  // ADD EXPENSE
  void addExpense(Expense expense) {
    setState(() {
      expenses.add(expense);
    });

    saveExpenses();
  }

  // DELETE EXPENSE
  void deleteExpense(int index) {
    setState(() {
      expenses.removeAt(index);
    });

    saveExpenses();
  }

  // TOTAL CALCULATION
  double get totalExpense {
    double total = 0;
    for (var e in expenses) {
      total += e.amount;
    }
    return total;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("Expense Tracker"),
      ),

      body: Column(
        children: [
          Card(
            margin: const EdgeInsets.all(12),
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                children: [
                  Text(
                    "Total: Rs ${totalExpense.toStringAsFixed(2)}",
                    style: const TextStyle(
                      fontSize: 20,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  Text("Transactions: ${expenses.length}"),
                ],
              ),
            ),
          ),

          Expanded(
            child: expenses.isEmpty
                ? const Center(child: Text("No Expenses Found"))
                : ListView.builder(
                    itemCount: expenses.length,
                    itemBuilder: (context, index) {
                      return ExpenseCard(
                        expense: expenses[index],
                        onDelete: () => deleteExpense(index),
                      );
                    },
                  ),
          ),
        ],
      ),

      floatingActionButton: FloatingActionButton(
        onPressed: () async {
          final result = await Navigator.push(
            context,
            MaterialPageRoute(
              builder: (context) => const AddExpenseScreen(),
            ),
          );

          if (result != null && result is Expense) {
            addExpense(result);
          }
        },
        child: const Icon(Icons.add),
      ),
    );
  }
}
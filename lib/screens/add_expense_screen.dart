import 'package:flutter/material.dart';
import '../models/expense.dart';

class AddExpenseScreen
    extends StatefulWidget {
  const AddExpenseScreen({
    super.key,
  });

  @override
  State<AddExpenseScreen>
      createState() =>
          _AddExpenseScreenState();
}

class _AddExpenseScreenState
    extends State<
        AddExpenseScreen> {

  final titleController =
      TextEditingController();

  final amountController =
      TextEditingController();

  Category selectedCategory =
      Category.food;

  DateTime selectedDate =
      DateTime.now();

  Future<void> pickDate() async {
    final pickedDate =
        await showDatePicker(
      context: context,
      initialDate: selectedDate,
      firstDate: DateTime(2000),
      lastDate: DateTime.now(),
    );

    if (pickedDate != null) {
      setState(() {
        selectedDate = pickedDate;
      });
    }
  }

  void saveExpense() {
    try {
      String title =
          titleController.text
              .trim();

      if (title.isEmpty) {
        throw Exception(
          "Title cannot be empty",
        );
      }

      double amount =
          double.parse(
        amountController.text,
      );

      if (amount <= 0) {
        throw Exception(
          "Amount must be greater than 0",
        );
      }

      Expense expense =
          Expense(
        title: title,
        amount: amount,
        category:
            selectedCategory,
        date: selectedDate,
      );

      Navigator.pop(
        context,
        expense,
      );
    } catch (e) {
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(
        SnackBar(
          content: Text(
            e.toString(),
          ),
        ),
      );
    }
  }

  @override
  Widget build(
      BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          "Add Expense",
        ),
      ),

      body: Padding(
        padding:
            const EdgeInsets.all(
                16),
        child: Column(
          children: [
            TextField(
              controller:
                  titleController,
              decoration:
                  const InputDecoration(
                labelText:
                    "Title",
                border:
                    OutlineInputBorder(),
              ),
            ),

            const SizedBox(
                height: 15),

            TextField(
              controller:
                  amountController,
              keyboardType:
                  TextInputType
                      .number,
              decoration:
                  const InputDecoration(
                labelText:
                    "Amount",
                border:
                    OutlineInputBorder(),
              ),
            ),

            const SizedBox(
                height: 15),

            Row(
              children: [
                Expanded(
                  child: Text(
                    "Date: ${selectedDate.day}/${selectedDate.month}/${selectedDate.year}",
                  ),
                ),
                TextButton.icon(
                  onPressed: pickDate,
                  icon: const Icon(
                    Icons.calendar_today,
                  ),
                  label: const Text(
                    "Set Date",
                  ),
                ),
              ],
            ),

            const SizedBox(
                height: 15),

            DropdownButtonFormField<
                Category>(
              initialValue:
                  selectedCategory,
              decoration:
                  const InputDecoration(
                border:
                    OutlineInputBorder(),
              ),
              items:
                  Category.values
                      .map((
                category,
              ) {
                return DropdownMenuItem(
                  value:
                      category,
                  child: Text(
                    category
                        .name
                        .toUpperCase(),
                  ),
                );
              }).toList(),
              onChanged:
                  (value) {
                if (value !=
                    null) {
                  setState(() {
                    selectedCategory =
                        value;
                  });
                }
              },
            ),

            const SizedBox(
                height: 20),

            SizedBox(
              width:
                  double.infinity,
              child:
                  ElevatedButton(
                onPressed:
                    saveExpense,
                child:
                    const Text(
                  "Save Expense",
                ),
              ),
            )
          ],
        ),
      ),
    );
  }
}

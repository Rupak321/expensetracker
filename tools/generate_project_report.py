from pathlib import Path


OUT = Path("Expense_Tracker_Project_Report.pdf")


PAGES = [
    [
        ("h1", "Expense Tracker Application - Project Report"),
        ("p", "Project: Flutter Expense Tracker"),
        ("p", "Prepared for: Academic project documentation"),
        ("p", "Date: 16 June 2026"),
        ("h2", "1. Application Summary"),
        ("p", "The Expense Tracker application is a simple Flutter mobile app used to record daily expenses. The user can add an expense title, amount, category, and date. The home screen displays the total expense amount, the number of transactions, and a list of saved expense records."),
        ("p", "The application stores expenses locally using SharedPreferences. Each Expense object is converted into a map, encoded as JSON, and saved as a string list. When the app starts, saved records are loaded back into Expense objects and shown on the screen."),
        ("h2", "2. Main Features"),
        ("bullet", "Add a new expense with title, amount, category, and selected date."),
        ("bullet", "View all expenses in a scrollable list."),
        ("bullet", "Display total expense amount and transaction count."),
        ("bullet", "Delete an expense from the list."),
        ("bullet", "Persist expenses locally using SharedPreferences."),
    ],
    [
        ("h2", "3. Project Structure"),
        ("code", """lib/
  main.dart
  models/
    expense.dart
  screens/
    home_screen.dart
    add_expense_screen.dart
  widgets/
    expense_card.dart"""),
        ("h2", "4. Flutter Concepts Used"),
        ("h3", "MaterialApp and ThemeData"),
        ("p", "Used in lib/main.dart to create the root Flutter application, remove the debug banner, set the app title, apply a basic blue theme, and load HomeScreen as the first screen."),
        ("code", """return MaterialApp(
  debugShowCheckedModeBanner: false,
  title: 'Expense Tracker',
  theme: ThemeData(
    primarySwatch: Colors.blue,
  ),
  home: const HomeScreen(),
);"""),
        ("h3", "StatelessWidget"),
        ("p", "Used for MyApp and ExpenseCard. These widgets do not manage their own changing state. ExpenseCard simply receives an Expense and displays it."),
        ("code", """class ExpenseCard extends StatelessWidget {
  final Expense expense;
  final VoidCallback onDelete;
}"""),
    ],
    [
        ("h3", "StatefulWidget and State"),
        ("p", "Used in HomeScreen and AddExpenseScreen because both screens need changing data. HomeScreen manages the expense list. AddExpenseScreen manages input fields, selected category, and selected date."),
        ("code", """class _HomeScreenState extends State<HomeScreen> {
  List<Expense> expenses = [];
}"""),
        ("h3", "setState"),
        ("p", "Used to refresh the UI after adding, deleting, loading, selecting category, or selecting date."),
        ("code", """setState(() {
  expenses.add(expense);
});"""),
        ("h3", "TextEditingController"),
        ("p", "Used in AddExpenseScreen to read text entered by the user for title and amount."),
        ("code", """final titleController = TextEditingController();
final amountController = TextEditingController();"""),
        ("h3", "Input Widgets"),
        ("p", "TextField is used for title and amount. DropdownButtonFormField is used for category selection. TextButton.icon opens the date picker."),
        ("code", """TextField(
  controller: amountController,
  keyboardType: TextInputType.number,
)"""),
    ],
    [
        ("h3", "Date Picker"),
        ("p", "Used in AddExpenseScreen so the user can select a date before saving an expense. The selected date is stored in selectedDate and passed to the Expense object."),
        ("code", """Future<void> pickDate() async {
  final pickedDate = await showDatePicker(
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
}"""),
        ("h3", "Navigator"),
        ("p", "Navigator.push opens the AddExpenseScreen. Navigator.pop returns the newly created Expense object back to HomeScreen."),
        ("code", """final result = await Navigator.push(
  context,
  MaterialPageRoute(
    builder: (context) => const AddExpenseScreen(),
  ),
);"""),
        ("code", """Navigator.pop(context, expense);"""),
    ],
    [
        ("h3", "ListView.builder"),
        ("p", "Used in HomeScreen to efficiently display all saved expenses. It builds one ExpenseCard for each expense item."),
        ("code", """ListView.builder(
  itemCount: expenses.length,
  itemBuilder: (context, index) {
    return ExpenseCard(
      expense: expenses[index],
      onDelete: () => deleteExpense(index),
    );
  },
)"""),
        ("h3", "SharedPreferences and JSON"),
        ("p", "Used for local storage. Expenses are converted to maps, encoded to JSON strings, and saved as a string list. This allows the data to remain after closing the app."),
        ("code", """final List<String> data = expenses.map((e) {
  return jsonEncode(e.toMap());
}).toList();

await prefs.setStringList('expenses', data);"""),
        ("h3", "Model Class and Enum"),
        ("p", "Expense represents one expense record. Category is an enum used to restrict category values to food, transport, shopping, and entertainment."),
        ("code", """enum Category {
  food,
  transport,
  shopping,
  entertainment,
}"""),
    ],
    [
        ("h2", "5. Data Flow Diagram - Level 0"),
        ("code", """              +----------------+
              |      User      |
              +-------+--------+
                      |
                      | expense details
                      v
        +-------------+--------------+
        |   Expense Tracker App      |
        | add, view, delete expense  |
        +-------------+--------------+
                      |
                      | JSON string list
                      v
              +-------+--------+
              | Local Storage  |
              | SharedPrefs    |
              +----------------+"""),
        ("h2", "6. Data Flow Diagram - Level 1"),
        ("code", """User
  |
  | enters title, amount, category, date
  v
+-------------------+       creates       +----------------+
| Add Expense Form  +-------------------->+ Expense Object |
+-------------------+                     +-------+--------+
                                                   |
                                                   | returns object
                                                   v
+-------------------+       updates       +--------+-------+
| Home Screen List  +<--------------------+ App State      |
+---------+---------+                     +--------+-------+
          |                                        |
          | displays cards                         | save/load
          v                                        v
+-------------------+                     +----------------+
| ExpenseCard Widget|                     | SharedPrefs DB |
+-------------------+                     +----------------+"""),
    ],
    [
        ("h2", "7. Use Case Diagram"),
        ("code", """                 +--------------------------------+
                 |      Expense Tracker System     |
                 |                                |
User ----------->|  Add Expense                    |
User ----------->|  Select Expense Date            |
User ----------->|  Select Category                |
User ----------->|  View Expense List              |
User ----------->|  View Total Expense             |
User ----------->|  Delete Expense                 |
                 |                                |
                 |  Save Expenses Locally          |
                 |  Load Expenses on App Start     |
                 +--------------------------------+"""),
        ("h2", "8. Use Case Details"),
        ("bullet", "Add Expense: User enters title and amount, chooses category and date, then taps Save Expense."),
        ("bullet", "Select Expense Date: User taps Set Date and chooses a date using the date picker."),
        ("bullet", "View Expense List: User sees saved expenses displayed as cards on HomeScreen."),
        ("bullet", "View Total Expense: App calculates and displays the sum of all expense amounts."),
        ("bullet", "Delete Expense: User taps the delete icon on an ExpenseCard to remove the record."),
        ("bullet", "Save and Load Expenses: App stores expense data locally and loads it when opened again."),
    ],
    [
        ("h2", "9. Working Flow"),
        ("p", "When the application starts, main.dart runs MyApp, which opens HomeScreen. HomeScreen calls loadExpenses in initState to read saved data from SharedPreferences. If data exists, it is decoded from JSON and converted into Expense objects."),
        ("p", "When the user taps the floating action button, AddExpenseScreen opens. The user enters expense details and taps Save Expense. The screen validates title and amount, creates an Expense object, and returns it to HomeScreen using Navigator.pop."),
        ("p", "HomeScreen receives the result, adds it to the expense list, refreshes the UI using setState, and saves the updated list to SharedPreferences. When deleting, the selected item is removed and storage is updated again."),
        ("h2", "10. Conclusion"),
        ("p", "This project demonstrates important beginner-to-intermediate Flutter concepts such as widgets, state management with setState, navigation, form input, date selection, reusable widgets, model classes, enums, JSON conversion, and local persistent storage. The application is small, clear, and practical, making it suitable for learning how a Flutter app moves data between screens and keeps data saved locally."),
    ],
]


def escape_pdf(text):
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def wrap_text(text, width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if len(candidate) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def build_stream(items):
    y = 760
    parts = ["BT"]
    for kind, text in items:
        if kind == "h1":
            size, leading, width = 20, 25, 48
            lines = wrap_text(text, width)
            for line in lines:
                parts.append(f"/F1 {size} Tf 50 {y} Td ({escape_pdf(line)}) Tj")
                y -= leading
                parts.append(f"1 0 0 1 0 0 Tm")
            y -= 12
        elif kind == "h2":
            y -= 4
            size, leading, width = 15, 19, 62
            lines = wrap_text(text, width)
            for line in lines:
                parts.append(f"/F1 {size} Tf 50 {y} Td ({escape_pdf(line)}) Tj")
                y -= leading
                parts.append(f"1 0 0 1 0 0 Tm")
            y -= 5
        elif kind == "h3":
            size, leading, width = 12, 16, 78
            lines = wrap_text(text, width)
            for line in lines:
                parts.append(f"/F1 {size} Tf 50 {y} Td ({escape_pdf(line)}) Tj")
                y -= leading
                parts.append(f"1 0 0 1 0 0 Tm")
        elif kind == "p":
            for line in wrap_text(text, 88):
                parts.append(f"/F2 10 Tf 50 {y} Td ({escape_pdf(line)}) Tj")
                y -= 14
                parts.append(f"1 0 0 1 0 0 Tm")
            y -= 5
        elif kind == "bullet":
            for index, line in enumerate(wrap_text(text, 82)):
                prefix = "- " if index == 0 else "  "
                parts.append(f"/F2 10 Tf 60 {y} Td ({escape_pdf(prefix + line)}) Tj")
                y -= 14
                parts.append(f"1 0 0 1 0 0 Tm")
            y -= 2
        elif kind == "code":
            y -= 2
            for raw_line in text.splitlines():
                line = raw_line[:90]
                parts.append(f"/F3 8.5 Tf 60 {y} Td ({escape_pdf(line)}) Tj")
                y -= 11
                parts.append(f"1 0 0 1 0 0 Tm")
            y -= 9
    parts.append("ET")
    return "\n".join(parts).encode("latin-1", "replace")


def make_pdf():
    objects = []

    def add(obj):
        objects.append(obj)
        return len(objects)

    font1 = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
    font2 = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
    font3 = add(b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>")

    page_refs = []
    content_refs = []
    for page in PAGES:
        stream = build_stream(page)
        content_refs.append(add(b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream"))
        page_refs.append(None)

    pages_ref = len(objects) + len(PAGES) + 1

    for i, content_ref in enumerate(content_refs):
        page_refs[i] = add(
            f"<< /Type /Page /Parent {pages_ref} 0 R /MediaBox [0 0 595 842] "
            f"/Resources << /Font << /F1 {font1} 0 R /F2 {font2} 0 R /F3 {font3} 0 R >> >> "
            f"/Contents {content_ref} 0 R >>".encode()
        )

    kids = " ".join(f"{ref} 0 R" for ref in page_refs)
    pages = add(f"<< /Type /Pages /Kids [{kids}] /Count {len(page_refs)} >>".encode())
    catalog = add(f"<< /Type /Catalog /Pages {pages} 0 R >>".encode())

    pdf = [b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"]
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(sum(len(part) for part in pdf))
        pdf.append(f"{index} 0 obj\n".encode())
        pdf.append(obj)
        pdf.append(b"\nendobj\n")

    xref_offset = sum(len(part) for part in pdf)
    pdf.append(f"xref\n0 {len(objects) + 1}\n".encode())
    pdf.append(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        pdf.append(f"{offset:010d} 00000 n \n".encode())
    pdf.append(
        f"trailer\n<< /Size {len(objects) + 1} /Root {catalog} 0 R >>\n"
        f"startxref\n{xref_offset}\n%%EOF\n".encode()
    )

    OUT.write_bytes(b"".join(pdf))


if __name__ == "__main__":
    make_pdf()
    print(OUT.resolve())
